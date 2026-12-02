// Each beat: narration text + one visual. Durations are estimated from word count
// until the real voiceover exists; then they get replaced by audio timestamps.
const RANKS = [
  {n: 10, name: 'Murder', v: '69%'},
  {n: 9, name: 'Bank robbery', v: '~58%'},
  {n: 8, name: 'Aggravated assault', v: '52%'},
  {n: 7, name: 'Robbery', v: '36%'},
  {n: 6, name: 'Arson', v: '32%'},
  {n: 5, name: 'Theft', v: '19%'},
  {n: 4, name: 'Burglary', v: '17%'},
  {n: 3, name: 'Car theft', v: '11%'},
  {n: 2, name: 'Identity theft', v: '???'},
  {n: 1, name: 'AI-powered fraud', v: '???'},
];
const upTo = (n) => RANKS.filter((r) => r.n >= n);
const rank = (n) => ({type: 'rank', filled: upTo(n), current: n});

export const BEATS = [
  // HOOK
  {text: 'Almost one in three murders in America never gets solved.', v: {type: 'nightBig', big: '1 in 3', sub: 'murders never solved'}},
  {text: "And that's the crime police are best at.", v: {type: 'nightBadge', line: 'the BEST-solved crime'}},
  {text: 'Last year was actually their best year at solving murders since 1988.', v: {type: 'nightBig', big: '1988', sub: 'best year since'}},
  {text: 'So what happens with everything else?', v: {type: 'nightBig', big: '?', sub: ''}},
  {text: 'I went through the FBI’s newest numbers, the ones that just came out, and ranked crimes from the ones police solve the most to the ones they almost never solve.', v: {type: 'doc', title: 'FBI · Reported Crimes in the Nation, 2025', line: '68.8% of murder offenses … were cleared.', source: 'FBI UCR, released Aug 2026'}},
  {text: 'And the one at the bottom is about to get a lot worse, because of AI.', v: {type: 'rankEmpty'}},

  // #10 MURDER
  {text: 'Number ten. Murder.', v: rank(10)},
  {text: 'In 2025, police solved about 69 percent of murders. And by solved, the FBI basically means somebody got arrested and charged.', v: {type: 'dots', from: 100, to: 69, sub: 'murders solved'}},
  {text: 'That still leaves about 31 out of every 100 with nobody charged.', v: {type: 'dots', from: 69, to: 69, label: '31', sub: 'nobody charged'}},
  {text: 'Quick note on that word, solved. The FBI calls it cleared, and it counts the crime, not the conviction. A case is cleared when someone is arrested and charged. Or in rare cases, when police know exactly who did it but can’t make the arrest, like if the suspect has died.', v: {type: 'doc', title: 'FBI · how a crime is “cleared”', line: 'arrested & charged, or cleared by “exceptional means”', source: 'FBI Uniform Crime Reporting'}},
  {text: 'So cleared does not mean convicted. Some of these cases still fall apart in court. Keep that in mind, because every number on this list is the best case.', v: {type: 'paperBig', big: 'cleared ≠ convicted', sub: 'every number here is the best case'}},
  {text: 'Murder gets the most detectives, the most lab work and the most time.', v: {type: 'desk', files: 3, line: 'top priority'}},
  {text: 'And most victims were not killed by a stranger. In the FBI’s data, only about 11 percent of murders were by someone the victim didn’t know.', v: {type: 'bars', items: [{name: 'stranger', v: 11, label: '11%', color: '#c8372d'}, {name: 'knew them', v: 48, label: '48%'}, {name: 'unknown', v: 41, label: '41%', color: '#b9ae9c'}]}},
  {text: 'So keep one rule in mind for this whole list.', v: {type: 'paperBig', big: 'The rule'}},
  {text: 'When there’s a witness or a relationship, crimes get solved. When there isn’t, they mostly don’t.', v: {type: 'rule'}},

  // HISTORY
  {text: 'And 69 percent actually sounds bad once you see where it used to be.', v: {type: 'paperBig', big: '69%', sub: 'is that good?'}},
  {text: 'In the early 1960s, the FBI reported police solving over 90 percent of murders.', v: {type: 'line', pts: [[0, 93]], labels: [{i: 0, text: '1962: 93%'}], dur: 0.6}},
  {text: 'Then it slid for decades, all the way down to around half by 2023. Basically a coin flip.', v: {type: 'line', pts: [[0, 93], [0.45, 66], [0.9, 50]], labels: [{i: 0, text: '93%'}, {i: 2, text: '~50%'}], dur: 2.8}},
  {text: 'Researchers still argue about why, but one big explanation is guns. In 2025, about 72 percent of murders involved a firearm. Shootings tend to be quicker, from farther away, and harder to tie to one specific person.', v: {type: 'paperBig', big: 'why?', sub: 'researchers still argue'}},
  {text: 'Then in 2025 it jumped back up to almost 69 percent. The best since 1988, in the same year murders dropped at a record pace.', v: {type: 'line', pts: [[0, 93], [0.45, 66], [0.9, 50], [1, 69]], labels: [{i: 3, text: '2025: 69%'}], dur: 2.4, note: 'FBI; Cook & Mancik (2024)'}},
  {text: 'So murder is getting better. Now watch how fast the rest of this list falls apart.', v: rank(10)},

  // #9 BANK ROBBERY
  {text: 'Number nine. Bank robbery.', v: rank(9)},
  {text: 'It sounds like the big-league crime, but it’s one of the easiest for police to crack. The FBI’s last big report on it put the solve rate close to 60 percent.', v: {type: 'bank', line: '~58% solved', note: 'FBI special report, 2001 data'}},
  {text: 'Banks have cameras on your face, tellers who saw you up close, dye packs in the cash, and the FBI on the case.', v: {type: 'bank', line: 'cameras · tellers · dye packs · FBI'}},
  {text: 'And the average take is reportedly only a few thousand dollars. Which is probably why bank robberies have gotten pretty rare.', v: {type: 'paperBig', big: 'a few grand', sub: 'average take (reportedly)'}},

  // #8 AGG ASSAULT
  {text: 'Number eight. Aggravated assault. That’s an attack with a weapon, or one that seriously hurts someone.', v: rank(8)},
  {text: 'Police solve a little over half. Same pattern as murder. The victim was right there, and a lot of the time they know who did it.', v: {type: 'dots', from: 100, to: 52, sub: 'solved'}},

  // #7 ROBBERY
  {text: 'Number seven. Robbery.', v: rank(7)},
  {text: 'Taking something from a person by force or threat. Police solve about 36 percent.', v: {type: 'dots', from: 100, to: 36, sub: 'solved'}},
  {text: 'So what’s the difference from a bank? Where it happens. A street robbery is fast, it’s often a stranger, and there might not be a camera for blocks.', v: {type: 'street'}},
  {text: 'The victim did see them. Just maybe for a couple of seconds, in the dark.', v: {type: 'street', line: '2 seconds. in the dark.'}},

  // #6 ARSON
  {text: 'Number six. Arson. About 32 percent.', v: rank(6)},
  {text: 'And arson has a problem built right in: the fire burns up a lot of the evidence. Investigators sometimes have to prove the fire was set on purpose before they can even start looking for a person.', v: {type: 'fire', line: 'the evidence burns too'}},

  // #5 THEFT
  {text: 'Number five. Theft. Stolen bikes, shoplifting, stuff taken out of cars.', v: rank(5)},
  {text: 'Police solve about 19 percent.', v: {type: 'dots', from: 100, to: 19, sub: 'solved'}},
  {text: 'And that’s only the theft police actually hear about. Government surveys find most property crime never gets reported at all.', v: {type: 'theft', line: 'most never get reported'}},
  {text: 'People figure it isn’t worth the hassle. And looking at these numbers, it’s kind of hard to blame them.', v: {type: 'shrug'}},
  {text: 'And this matters for the whole list. The FBI only counts crimes police know about. But the government also runs a huge survey that asks people directly whether they were a victim, whether they called the police or not.', v: {type: 'bars', items: [{name: 'property crime reported', v: 30, label: '~30%'}, {name: 'never reported', v: 70, label: '~70%', color: '#b9ae9c'}]}},
  {text: 'And by that survey, only about 30 percent of property crime gets reported. So for theft, the real odds of getting caught are even lower than the number on screen.', v: {type: 'paperBig', big: 'even lower', sub: 'than the official number'}},

  // #4 BURGLARY
  {text: 'Number four. Burglary. About 17 percent, so roughly one in six.', v: rank(4)},
  {text: 'And fewer than half of burglaries get reported in the first place.', v: {type: 'dots', from: 100, to: 43, sub: 'even reported'}},
  {text: 'Put those together, and only about 2 or 3 out of every 100 burglaries end with somebody in prison.', v: {type: 'dots', from: 43, to: 3, red: true, label: '2-3', sub: 'end in prison'}},
  {text: 'But burglary has a twist that flips that number completely. The people who keep doing it almost always get caught in the end, and it comes down to simple math.', v: {type: 'house', line: 'the twist'}},
  {text: 'That one gets its own video. It’s the next one on this channel.', v: {type: 'paperBig', big: 'next video', sub: 'the burglary math'}},

  // #3 CAR THEFT
  {text: 'Number three. Car theft. The least-solved crime on the FBI’s main list.', v: rank(3)},
  {text: 'Police solve about 11 percent. Barely one in ten.', v: {type: 'dots', from: 100, to: 11, sub: 'solved'}},
  {text: 'But here’s the strange part. Most stolen cars actually come back.', v: {type: 'car', line: 'most come back'}},
  {text: 'The National Insurance Crime Bureau found more than 85 percent of stolen passenger cars were recovered, and about a third were found within a day.', v: {type: 'bars', items: [{name: 'cars recovered', v: 85, label: '85%'}, {name: 'thieves caught', v: 11, label: '11%', color: '#c8372d'}]}},
  {text: 'And car theft is actually one of the most reported crimes there is. About 72 percent get reported, mostly because your insurance company won’t pay out without a police report. So police know about almost all of them, and they still solve barely one in ten.', v: {type: 'bars', items: [{name: 'reported', v: 72, label: '72%'}, {name: 'solved', v: 11, label: '11%', color: '#c8372d'}]}},
  {text: 'So the car comes back. The person who took it usually doesn’t. It turns up abandoned somewhere, with nobody attached to it.', v: {type: 'car', line: 'nobody attached', empty: true}},
  {text: 'And in 2023, car theft got weird. For years the most stolen vehicles in America were full-size pickup trucks. Then the top three flipped to a Hyundai Elantra, a Hyundai Sonata, and a Kia Optima.', v: {type: 'bars', items: [{name: 'Elantra', v: 48445, label: '48,445'}, {name: 'Sonata', v: 42813, label: '42,813'}, {name: 'Optima', v: 30204, label: '30,204'}]}},
  {text: 'A lot of those models were missing a basic anti-theft part, and a trick spread across social media. The National Insurance Crime Bureau pointed straight at those viral videos. It ended with Hyundai and Kia agreeing to pay up to 145 million dollars in a class-action settlement.', v: {type: 'paperBig', big: '$145 million', sub: 'class-action settlement'}},
  {text: 'The good news: car thefts dropped about 23 percent in 2025, to the lowest rate in twenty years.', v: {type: 'paperBig', big: '−23%', sub: 'car thefts in 2025'}},

  // #2 IDENTITY THEFT
  {text: 'Number two, and now we fall off the FBI’s list entirely.', v: rank(2)},
  {text: 'Identity theft. There isn’t even an official national number for how many get solved.', v: {type: 'laptop', line: 'solve rate: ???'}},
  {text: 'The FTC got more than a million identity theft reports in 2024. And that’s only the people who bothered to file one.', v: {type: 'counter', to: 1135000, prefix: '', sub: 'identity theft reports, 2024 (FTC)'}},
  {text: 'The person behind it could be in another state, or another country. So which police department takes the case? A lot of the time, nobody really does.', v: {type: 'laptop', line: 'whose case is it?', globe: true}},

  // #1 AI FRAUD
  {text: 'And number one. The version of this that’s growing the fastest right now. Fraud, powered by AI.', v: rank(1)},
  {text: 'In its 2025 report, the FBI counted AI-related scams as their own category for the first time. About 893 million dollars in reported losses, from over 22,000 complaints.', v: {type: 'counter', to: 893000000, sub: 'AI-related losses reported to the FBI, 2025'}},
  {text: 'One version is the fake emergency call. Your phone rings, and it sounds exactly like your kid or your grandparent, panicking and asking for money.', v: {type: 'phone', line: '"it’s me, I need help"'}},
  {text: 'Except it isn’t them. It’s a cloned voice, built from a few seconds of audio pulled off social media.', v: {type: 'phone', line: 'cloned voice', glitch: true}},
  {text: 'This actually happened to a mom in Scottsdale, Arizona named Jennifer DeStefano. She picked up a call from a number she didn’t know, and heard her fifteen-year-old daughter sobbing.', v: {type: 'phone', line: 'Scottsdale, AZ', ring: true}},
  {text: 'Then a man got on the line and demanded a ransom. But her daughter was never kidnapped. She was safe the whole time. The voice was fake.', v: {type: 'phone', line: 'the voice was fake', glitch: true}},
  {text: 'She told the story to the U.S. Senate in 2023. She said she never once doubted it was her daughter.', v: {type: 'doc', title: 'U.S. Senate Judiciary Committee · June 13, 2023', line: 'Testimony of Jennifer DeStefano', source: 'judiciary.senate.gov'}},
  {text: 'The FBI says those fake family emergency calls alone cost people more than 5 million dollars last year. And that’s only from victims who realized the voice was AI.', v: {type: 'counter', to: 5000000, sub: 'cloned-voice “emergency” scams, 2025 (FBI)'}},
  {text: 'Another version is a person who doesn’t exist at all. The FBI describes synthetic identities: fake people, with AI-made documents, used to open real accounts.', v: {type: 'idcard'}},
  {text: 'And the biggest one by far is fake investments. People reported losing about 632 million dollars to AI-linked investment scams in 2025. Fake experts, fake videos, fake returns.', v: {type: 'counter', to: 632000000, sub: 'AI-linked investment fraud, 2025 (FBI)'}},
  {text: 'And that’s why this is number one. Remember the rule? Crimes get solved when there’s a witness or a relationship.', v: {type: 'rule'}},
  {text: 'AI can fake both. The witness heard a voice that never existed. The relationship is with a person who was never real.', v: {type: 'rule', crossed: true}},
  {text: 'Overall, Americans reported losing about 16 billion dollars to fraud in 2025. Up a third from the year before.', v: {type: 'counter', to: 15900000000, sub: 'fraud losses reported to the FTC, 2025'}},
  {text: 'To be fair, police are starting to use AI too, to sort evidence and spot patterns. But right now, the scammers are moving faster.', v: {type: 'paperBig', big: 'cops vs scammers', sub: 'scammers are ahead'}},
  {text: 'One thing that actually helps, and the FBI has recommended it: pick a family code word. If you ever get a panicked call from someone you love, ask for the word. A cloned voice won’t know it.', v: {type: 'paperBig', big: 'family code word', color: '#c8372d'}},

  // ENDING
  {text: 'So here’s the whole list.', v: {type: 'rank', filled: RANKS, current: null}},
  {text: 'And the rule held all the way down. A witness or a relationship, and it gets solved. Crimes against stuff, by strangers, with nobody watching, mostly don’t.', v: {type: 'rule'}},
  {text: 'And AI is starting to make the witness and the relationship easy to fake.', v: {type: 'rule', crossed: true}},
  {text: 'But if all this makes you think burglars are getting away with it, watch the next video. The math says almost all of them get caught eventually.', v: {type: 'endcard'}},
];

const WPS = 160 / 60;
// Uses real voiceover durations when public/audio/manifest.json has them,
// otherwise estimates from word count (silent draft).
export const withTiming = (beats, manifest = {}) => {
  let t = 0;
  return beats.map((b, i) => {
    const m = manifest[String(i)];
    const words = b.text.split(/\s+/).length;
    const gap = b.v.type === 'rank' ? 0.55 : 0.3;
    const d = m ? m.dur + gap : Math.max(2.2, words / WPS + 0.45);
    const o = {...b, start: t, dur: d, audio: m ? m.file : null};
    t += d; return o;
  });
};
