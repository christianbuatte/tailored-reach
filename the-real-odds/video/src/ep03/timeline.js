// THE REAL ODDS, Ep. 03: what's actually most likely to kill you.
// Numbers: NSC / NCHS 2024 "Odds of Dying" (as republished by Triple-I, iii.org):
// lifetime odds = (population / deaths) / life expectancy (79.0).
// Heart 683,491 deaths -> 1 in 6; cancer 619,876 -> 1 in 7; stroke 166,852 -> 1 in 26
// (same NSC method, population ~340M). Opioids 1 in 84 (51,088). All motor vehicle 1 in 101 (42,789).
// Pedestrians 1 in 492 (8,747). Fire 1 in 1,365 (3,155). Stairs 1 in 1,452 (2,965).
// Pool drowning 1 in 4,887 (881). Ladder 1 in 7,661 (562). Air & space transport 1 in 13,247 (325).
// Storms 1 in 14,115 (305). Dog 1 in 33,899 (127). Flood 1 in 143,507 (30). Earthquake 1 in 165,585 (26).
// Accidental gun discharge 404 deaths (1 in 10,656). Overdose deaths 2024 ~79,000 (Triple-I/CDC) vs 100k+ in 2023.
// Gigerenzer (2006, Risk Analysis): ~1,595 excess road deaths in 12 months after 9/11. Heart: 683,491/yr = one every ~46s.
// Powerball jackpot 1 in 292,201,338. CDC: drowning leading cause of death ages 1-4; falls leading injury death 65+.
// NFPA: cooking #1 cause of home fires, smoking #1 cause of home fire deaths. NHTSA: motorcyclists ~20x+ per VMT; speeding ~29%.
// Lightning 15 deaths (too few for odds). Sharks: ISAF 2024, one U.S. unprovoked fatality (Oahu).

export const BEATS = [
  // HOOK
  {text: 'Last year in America, sharks killed one person.', v: {a: {img: 'e3_shark', call: 'SHARKS: 1'}, type: 'art'}},
  {text: 'Dogs killed a hundred and twenty-seven.', v: {a: {img: 'e3_dog', call: 'DOGS: 127', color: '#ffd23f'}, type: 'art'}},
  {text: 'And stairs killed almost three thousand.', v: {a: {bg: 'bg_whiteboard'}, type: 'bars', items: [{name: 'sharks', v: 1, label: '1', color: '#4caf6e'}, {name: 'dogs', v: 127, label: '127', color: '#e8a33d'}, {name: 'stairs', v: 2965, label: '2,965', color: '#c8372d'}]}},
  {text: 'The things we’re scared of and the things that actually get us are almost never the same.', v: {a: {img: 'e3_fear', call: 'SCARED OF ≠ KILLED BY'}, type: 'art'}},
  {text: 'So I ranked ten ways to die by the real odds, from the government’s newest death data. And number one isn’t on anybody’s list of fears.', v: {a: {img: 'e3_list', call: '10 WAYS TO DIE. REAL ODDS.', color: '#ffd23f'}, type: 'art'}},
  {text: 'Before we start, guess what you think number one is, and put it in the comments. Most people get it wrong.', v: {a: {img: 'e3_guess', call: 'GUESS #1 IN THE COMMENTS', color: '#ffd23f'}, type: 'art'}},

  // HOW ODDS WORK
  {text: 'Quick note on how these odds work.', v: {a: {img: 'e3_math', call: 'HOW THE ODDS WORK'}, type: 'art'}},
  {text: 'The National Safety Council takes how many Americans died from something in a year, compares it to the whole population, and stretches it over an average lifetime.', v: {a: {bg: 'bg_report'}, type: 'doc', title: 'National Safety Council · Odds of Dying', line: 'deaths in one year ÷ population, over a 79-year lifetime', source: 'NSC / National Center for Health Statistics, 2024 data'}},
  {text: 'So it’s the odds for the average American, not for you specifically. If you never swim, your drowning odds are basically zero.', v: {a: {img: 'e3_average', call: 'AVERAGE AMERICAN, NOT YOU'}, type: 'art'}},

  // 10 SHARKS
  {text: 'Number ten. Sharks.', v: {a: {img: 'e3_shark', call: '#10 SHARKS', color: '#ffd23f'}, type: 'art'}},
  {text: 'The whole world had forty-seven unprovoked shark bites in 2024. Only one person in America died, a surfer off Oahu.', v: {a: {img: 'e3_surfer', call: '47 BITES WORLDWIDE. 1 U.S. DEATH.'}, type: 'art'}},
  {text: 'It happens so rarely that the Safety Council doesn’t even put it on the list. There aren’t enough deaths to calculate the odds.', v: {a: {img: 'e3_shrug_chart', call: 'TOO RARE TO CALCULATE'}, type: 'art'}},

  // 9 LIGHTNING
  {text: 'Number nine. Lightning.', v: {a: {img: 'e3_lightning', call: '#9 LIGHTNING', color: '#ffd23f'}, type: 'art'}},
  {text: 'Fifteen deaths in all of 2024. Also too rare for official odds. You have a better chance of dying in a flood, which is about one in a hundred and forty thousand.', v: {a: {img: 'e3_flood', call: 'FLOOD: 1 IN 143,507'}, type: 'art'}},
  {text: 'Earthquakes are even rarer, twenty-six deaths. Hurricanes and tornadoes are bigger, about three hundred, or one in fourteen thousand.', v: {a: {img: 'e3_storm', call: 'STORMS: 1 IN 14,115'}, type: 'art'}},
  {text: 'For scale, the odds of winning the Powerball jackpot are about one in two hundred and ninety-two million. You are far more likely to die in an earthquake than to win the lottery. And earthquakes almost never kill anyone here.', v: {a: {img: 'e3_lottery', call: 'POWERBALL: 1 IN 292 MILLION'}, type: 'art'}},
  {text: 'The rule for lightning is simple, and the weather service literally made it a slogan. When thunder roars, go indoors.', v: {a: {img: 'e3_thunder', call: 'WHEN THUNDER ROARS, GO INDOORS', color: '#7ee081'}, type: 'art'}},

  // 8 DOGS
  {text: 'Number eight. Dogs.', v: {a: {img: 'e3_dog', call: '#8 DOGS', color: '#ffd23f'}, type: 'art'}},
  {text: 'A hundred and twenty-seven deaths. Lifetime odds of about one in thirty-four thousand.', v: {a: {bg: 'bg_whiteboard'}, type: 'counter', to: 33899, prefix: '1 in ', sub: 'lifetime odds'}},
  {text: 'That makes the dog on your couch more than a hundred times deadlier than every shark in the ocean, at least to Americans.', v: {a: {img: 'e3_couch_dog', call: '100X SHARKS'}, type: 'art'}},

  // 7 PLANES (vs ladder)
  {text: 'Number seven. Planes.', v: {a: {img: 'e3_plane', call: '#7 PLANES', color: '#ffd23f'}, type: 'art'}},
  {text: 'Three hundred and twenty-five people died in air crashes in 2024. Lifetime odds, about one in thirteen thousand.', v: {a: {bg: 'bg_whiteboard'}, type: 'counter', to: 13247, prefix: '1 in ', sub: 'lifetime odds'}},
  {text: 'But almost all of those are small private planes, not airliners. Big U.S. airlines can go years without a single passenger dying in a crash.', v: {a: {img: 'e3_small_plane', call: 'MOSTLY SMALL PLANES'}, type: 'art'}},
  {text: 'Your ladder, on the other hand, killed five hundred and sixty-two people. It’s almost twice as deadly as flying.', v: {a: {img: 'e3_ladder', call: 'LADDER: 1 IN 7,661', color: '#ff4d4d'}, type: 'art'}},
  {text: 'Quick game. Which killed more Americans in 2024: plane crashes, or guns going off by accident?', v: {a: {img: 'e3_quiz', call: 'PLANES OR ACCIDENTAL GUNSHOTS?', color: '#ffd23f'}, type: 'art'}},
  {text: 'Accidental gunshots. Four hundred and four, to three hundred and twenty-five.', v: {a: {bg: 'bg_whiteboard'}, type: 'bars', items: [{name: 'plane crashes', v: 325, label: '325', color: '#4caf6e'}, {name: 'accidental gunshots', v: 404, label: '404', color: '#c8372d'}]}},

  // 6 POOLS
  {text: 'Number six. Swimming pools.', v: {a: {img: 'e3_pool', call: '#6 POOLS', color: '#ffd23f'}, type: 'art'}},
  {text: 'Eight hundred and eighty-one deaths. About one in five thousand.', v: {a: {bg: 'bg_whiteboard'}, type: 'counter', to: 4887, prefix: '1 in ', sub: 'lifetime odds'}},
  {text: 'And it doesn’t look like the movies. Real drowning is quiet. No yelling, no splashing. People can drown a few feet from someone who doesn’t notice.', v: {a: {img: 'e3_quiet', call: 'DROWNING IS QUIET'}, type: 'art'}},
  {text: 'For kids between one and four years old, the CDC says drowning is the leading cause of death. More than car crashes. Usually in a pool at home.', v: {a: {img: 'e3_pool_fence', call: '#1 KILLER OF KIDS 1–4', color: '#ff4d4d'}, type: 'art'}},

  // 5 STAIRS
  {text: 'Number five. Stairs.', v: {a: {img: 'e3_stairs', call: '#5 STAIRS', color: '#ffd23f'}, type: 'art'}},
  {text: 'Two thousand nine hundred and sixty-five deaths. Lifetime odds, one in fourteen hundred.', v: {a: {bg: 'bg_whiteboard'}, type: 'counter', to: 1452, prefix: '1 in ', sub: 'lifetime odds'}},
  {text: 'Most of those are older adults. A fall that a twenty-year-old walks off can kill someone who’s eighty.', v: {a: {img: 'e3_grandpa', call: 'MOSTLY OLDER ADULTS'}, type: 'art'}},
  {text: 'And stairs are only part of it. Counting every kind of fall, the CDC says tens of thousands of older Americans die from falls every year. It’s the top cause of injury death for people over sixty-five.', v: {a: {img: 'e3_fall', call: 'FALLS: #1 INJURY KILLER 65+'}, type: 'art'}},

  // 4 FIRE
  {text: 'Number four. Fire.', v: {a: {img: 'e3_fire', call: '#4 FIRE', color: '#ffd23f'}, type: 'art'}},
  {text: 'About thirty-one hundred deaths, and slightly worse odds than stairs, one in thirteen hundred.', v: {a: {bg: 'bg_whiteboard'}, type: 'counter', to: 1365, prefix: '1 in ', sub: 'lifetime odds'}},
  {text: 'Most of them happen at home, at night, and it’s usually the smoke, not the flames. Fire safety groups find most home fire deaths happen where there’s no smoke alarm, or one that didn’t work.', v: {a: {img: 'e3_alarm', call: 'NO WORKING SMOKE ALARM', color: '#ff4d4d'}, type: 'art'}},
  {text: 'The most common way a home fire starts is cooking. The deadliest is a cigarette, usually someone falling asleep.', v: {a: {img: 'e3_cigarette', call: 'DEADLIEST START: A CIGARETTE'}, type: 'art'}},

  // RULE
  {text: 'Notice the pattern yet?', v: {a: {img: 'e3_pattern', call: 'NOTICE THE PATTERN?'}, type: 'art'}},
  {text: 'The more dramatic something is, the less likely it is to kill you. Sharks, lightning, plane crashes make the news. Stairs never do.', v: {a: {img: 'e3_news', call: 'DRAMATIC = RARE', color: '#ffd23f'}, type: 'art'}},
  {text: 'Psychologists have a name for this. We judge how likely something is by how easily we can picture it. And we can picture a shark attack. Nobody pictures a staircase.', v: {a: {img: 'e3_brain', call: 'IF YOU CAN PICTURE IT, IT FEELS LIKELY'}, type: 'art'}},
  {text: 'And getting this wrong can kill people. After September eleventh, millions of Americans were scared to fly, so they drove instead.', v: {a: {img: 'e3_highway', call: 'AFTER 9/11, PEOPLE DROVE'}, type: 'art'}},
  {text: 'A risk researcher named Gerd Gigerenzer later estimated that about fifteen hundred extra people died on the roads in the year after the attacks. More than died on the planes themselves.', v: {a: {bg: 'bg_report'}, type: 'doc', title: 'Gigerenzer, Risk Analysis (2006)', line: '~1,500 extra road deaths in the year after 9/11', source: 'Out of the frying pan into the fire'}},
  {text: 'Fear of the dramatic thing pushed them straight into the boring thing.', v: {a: {img: 'e3_boring', call: 'FEAR PUSHED THEM TO THE ROAD', color: '#ff4d4d'}, type: 'art'}},
  {text: 'And it only gets more boring from here.', v: {a: {img: 'e3_list', call: 'MORE BORING FROM HERE'}, type: 'art'}},

  // 3 CARS
  {text: 'Number three. Cars.', v: {a: {img: 'e3_car', call: '#3 CARS', color: '#ffd23f'}, type: 'art'}},
  {text: 'Almost forty-three thousand people died in crashes in 2024. That’s lifetime odds of about one in a hundred.', v: {a: {bg: 'bg_whiteboard'}, type: 'dots', from: 100, to: 1, red: true, label: '1 in 101', sub: 'die in a car crash'}},
  {text: 'Think about a hundred people you know. Statistically, one of them dies in a car.', v: {a: {img: 'e3_hundred', call: '1 OF 100 PEOPLE YOU KNOW'}, type: 'art'}},
  {text: 'And it’s not just drivers. Almost nine thousand were pedestrians, just walking.', v: {a: {img: 'e3_crosswalk', call: 'PEDESTRIANS: 1 IN 492'}, type: 'art'}},
  {text: 'Motorcycles are where it gets ugly. Mile for mile, federal data finds riders are more than twenty times as likely to die as people in cars.', v: {a: {img: 'e3_motorcycle', call: '20X DEADLIER PER MILE', color: '#ff4d4d'}, type: 'art'}},
  {text: 'And speeding shows up in close to three in ten crash deaths.', v: {a: {img: 'e3_speed', call: 'SPEEDING: ~3 IN 10'}, type: 'art'}},
  {text: 'The cheapest fix still works. Federal crash data finds about half the people killed in passenger vehicles weren’t wearing a seatbelt.', v: {a: {img: 'e3_seatbelt', call: 'HALF WEREN’T BUCKLED', color: '#7ee081'}, type: 'art'}},

  // 2 OVERDOSE
  {text: 'Number two. And this one shocks people. Accidental overdose.', v: {a: {img: 'e3_pills', call: '#2 OVERDOSE', color: '#ffd23f'}, type: 'art'}},
  {text: 'Opioids alone killed about fifty-one thousand people. Lifetime odds of one in eighty-four. Worse than driving.', v: {a: {bg: 'bg_whiteboard'}, type: 'bars', items: [{name: 'car crash', v: 42789, label: '42,789', color: '#e8a33d'}, {name: 'opioids', v: 51088, label: '51,088', color: '#c8372d'}]}},
  {text: 'A lot of it is fentanyl hidden in something else. People think they’re taking one thing and it’s laced with another.', v: {a: {img: 'e3_laced', call: 'HIDDEN FENTANYL', color: '#ff4d4d'}, type: 'art'}},
  {text: 'There is good news here, though. Overdose deaths dropped sharply in 2024, from over a hundred thousand a year to about seventy-nine thousand. One of the biggest drops ever recorded.', v: {a: {bg: 'bg_whiteboard'}, type: 'bars', items: [{name: '2023', v: 105000, label: '100,000+', color: '#c8372d'}, {name: '2024', v: 79000, label: '~79,000', color: '#e8a33d'}]}},
  {text: 'The overdose reversal spray, naloxone, has been sold over the counter since 2023. You can buy it at a pharmacy without a prescription.', v: {a: {img: 'e3_narcan', call: 'NALOXONE: NO PRESCRIPTION', color: '#7ee081'}, type: 'art'}},

  // 1 HEART
  {text: 'And number one.', v: {a: {img: 'e3_heart_tease', call: '#1', color: '#ff4d4d'}, type: 'art'}},
  {text: 'Your own heart.', v: {a: {img: 'e3_heart', call: 'HEART DISEASE', color: '#ff4d4d'}, type: 'art'}},
  {text: 'Six hundred and eighty-three thousand Americans died of heart disease in 2024. Lifetime odds of about one in six.', v: {a: {bg: 'bg_whiteboard'}, type: 'dots', from: 100, to: 17, red: true, label: '1 in 6', sub: 'die of heart disease'}},
  {text: 'Do the math on that and it’s one American about every forty-six seconds. Someone has died of it since this video started.', v: {a: {img: 'e3_clock', call: 'ONE EVERY 46 SECONDS', color: '#ff4d4d'}, type: 'art'}},
  {text: 'Cancer is right behind it at one in seven. Then stroke, at about one in twenty-six.', v: {a: {bg: 'bg_whiteboard'}, type: 'bars', items: [{name: 'heart disease', v: 683491, label: '1 in 6', color: '#c8372d'}, {name: 'cancer', v: 619876, label: '1 in 7', color: '#e8a33d'}, {name: 'stroke', v: 166852, label: '1 in 26', color: '#4caf6e'}]}},
  {text: 'Every single thing on this list combined doesn’t come close.', v: {a: {img: 'e3_scale', call: 'NOTHING ELSE IS CLOSE'}, type: 'art'}},
  {text: 'The difference is how slowly it builds. Blood pressure, cholesterol, smoking, not moving much. None of it hurts until the day it does.', v: {a: {img: 'e3_slow', call: 'IT DOESN’T HURT UNTIL IT DOES'}, type: 'art'}},
  {text: 'And here’s the thing. It’s the slowest, quietest, least dramatic way to go. Nobody makes a movie about it.', v: {a: {img: 'e3_couch', call: 'NO MOVIE ABOUT IT'}, type: 'art'}},
  {text: 'One thing worth knowing. The American Heart Association says CPR right away can double or triple someone’s chance of surviving a cardiac arrest. It takes about an hour to learn.', v: {a: {img: 'e3_cpr', call: 'LEARN CPR', color: '#7ee081'}, type: 'art'}},

  // END
  {text: 'So here’s the whole list. Sharks, lightning, dogs, planes, pools, stairs, fire, cars, overdoses, and your heart.', v: {a: {img: 'e3_all', call: 'THE WHOLE LIST'}, type: 'art'}},
  {text: 'The things we fear most make the news because they’re rare. The things that actually get us are too ordinary to notice.', v: {a: {img: 'e3_news', call: 'TOO ORDINARY TO NOTICE', color: '#ffd23f'}, type: 'art'}},
  {text: 'And if you want the odds on getting away with a crime, the last two videos ran the numbers on that. Spoiler: they’re worse than you think.', v: {a: {img: 'bg_briefing', call: 'WATCH NEXT:', sub: 'the crimes police almost never solve'}, type: 'art'}},
];
export {withTiming} from '../ep01/timeline.js';
