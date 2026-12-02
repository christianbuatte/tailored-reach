"""Stage 1 pilot: outlier scoring + topic clusters + title patterns."""
import json, re, sys
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

import glob
raw = [r for f in sorted(glob.glob('data/videos_raw_*.json')) for r in json.load(open(f))]
ch = pd.DataFrame([r for r in raw if r.get('recordType') == 'channel']).drop_duplicates('channelId')
v = pd.DataFrame([r for r in raw if r.get('recordType') == 'video'])
print('channels', len(ch), 'videos', len(v))

v = v[(v.isShort != True) & (v.isLive != True)]
v = v[v.durationSeconds.fillna(0) >= 240]           # long-form only
v = v[v.daysSincePublished.fillna(0) >= 7]          # let views settle
v['viewCount'] = pd.to_numeric(v.viewCount, errors='coerce')
v = v[v.viewCount.notna() & (v.daysSincePublished < 8000) & ~v.title.str.contains('Member Edition|Members only', case=False, na=False)]
v = v.drop_duplicates('videoId')

med = v.groupby('channelId').viewCount.median().rename('chMedian')
cnt = v.groupby('channelId').size().rename('nVids')
v = v.join(med, on='channelId').join(cnt, on='channelId')
v = v[v.nVids >= 5]
v['outlier'] = v.viewCount / v.chMedian.clip(lower=100)

subs = ch.set_index('channelId').subscriberCount
v['subs'] = v.channelId.map(subs).fillna(0)

# ---- topic clusters on channel title corpus
docs = v.groupby('channelId').title.apply(lambda t: ' '.join(t))
tf = TfidfVectorizer(stop_words='english', max_features=4000, min_df=2, ngram_range=(1, 2))
X = tf.fit_transform(docs)
K = int(sys.argv[1]) if len(sys.argv) > 1 else 14
km = KMeans(K, n_init=10, random_state=0).fit(X)
terms = np.array(tf.get_feature_names_out())
clabel = {}
for k in range(K):
    top = terms[km.cluster_centers_[k].argsort()[::-1][:8]]
    clabel[k] = ', '.join(top)
cl = pd.Series(km.labels_, index=docs.index)
v['cluster'] = v.channelId.map(cl)

chs = v.groupby('channelId').agg(name=('channelTitle', 'first'), median=('chMedian', 'first'),
                                 subs=('subs', 'first'), n=('nVids', 'first'),
                                 hits=('outlier', lambda s: (s >= 5).sum()),
                                 first=('daysSincePublished', 'max'), cluster=('cluster', 'first'))
rows = []
for k, g in chs.groupby('cluster'):
    vv = v[v.cluster == k]
    rows.append(dict(cluster=k, terms=clabel[k], channels=len(g),
                     big=(g.subs >= 500_000).sum(),
                     medViews=int(vv.viewCount.median()),
                     smallChMedViews=int(vv[vv.subs < 100_000].viewCount.median()) if (vv.subs < 100_000).any() else 0,
                     hitRate=round((vv.outlier >= 5).mean() * 100, 1),
                     smallHitRate=round((vv[vv.subs < 100_000].outlier >= 5).mean() * 100, 1),
                     examples=', '.join(g.sort_values('subs', ascending=False).name.head(5))))
cdf = pd.DataFrame(rows).sort_values('smallChMedViews', ascending=False)
pd.set_option('display.width', 250, 'display.max_colwidth', 90, 'display.max_rows', 200)
print('\n=== CLUSTERS')
print(cdf.to_string(index=False))

print('\n=== TOP OUTLIERS (>=5x channel median, sorted by views, subs<1M)')
o = v[(v.outlier >= 5) & (v.subs < 1_000_000)].sort_values('viewCount', ascending=False)
print(o[['channelTitle', 'subs', 'title', 'viewCount', 'outlier', 'daysSincePublished', 'cluster']].head(60).to_string(index=False))

# ---- title features: outliers vs the rest
def feats(t):
    return dict(number=bool(re.search(r'\d', t)), money=bool(re.search(r'\$|billion|million', t, re.I)),
                question=t.strip().endswith('?'), colon=(':' in t or '|' in t or ' - ' in t),
                howwhy=bool(re.match(r'(how|why|what)\b', t, re.I)),
                fall=bool(re.search(r'rise|fall|collapse|downfall|destroy|bankrupt|died|death of|end of', t, re.I)),
                scandal=bool(re.search(r'scam|fraud|lie|secret|hid|cover|scandal|exposed', t, re.I)),
                caps=bool(re.search(r'\b[A-Z]{3,}\b', t)), words=len(t.split()))
F = pd.DataFrame([feats(t) for t in v.title], index=v.index)
F['isOutlier'] = v.outlier >= 5
print('\n=== TITLE FEATURES (share of titles): outliers vs normal')
print(F.groupby('isOutlier').mean().T.round(2))

v.to_json('data/videos_scored.json', orient='records')
chs.to_csv('data/channels_scored.csv')
cdf.to_csv('data/clusters.csv', index=False)

# ---- young breakout channels: oldest scraped long-form video < 400 days and channel has few uploads
age = v.groupby('channelId').daysSincePublished.max()
chs['oldestDays'] = age
chs['totalUploads'] = chs.index.map(ch.set_index('channelId').videoCount).fillna(0)
young = chs[(chs.oldestDays < 400) & (chs.totalUploads <= 80) & (chs['median'] >= 20000)]
young = young.join(v.groupby('channelId').viewCount.max().rename('best'))
young['topTitle'] = v.sort_values('viewCount').groupby('channelId').title.last()
print('\n=== YOUNG BREAKOUTS (<400 days of uploads, <=80 videos, median >= 20k)')
print(young.sort_values('median', ascending=False)[['name', 'subs', 'totalUploads', 'oldestDays', 'median', 'best', 'cluster', 'topTitle']].to_string())
