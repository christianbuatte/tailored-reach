// THE REAL ODDS, Ep. 04: could you actually pull off a GTA heist in real life?
// Sources:
// FBI Bank Crime Statistics (2023: ~1,260 bank robberies, lowest in decades; robbery down 80%+ over 20 yrs, Jeff Asher analysis).
// FBI clearance: bank robbery historically ~58-60% cleared, far above other robbery/burglary (~13-17%) (as in Ep1).
// 18 U.S.C. 2113(a): up to 20 years; 2113(d) weapon/jeopardy: up to 25.
// Antwerp Diamond Centre, Feb 2003: ~$100M; garbage bags dumped near E19 incl. half-eaten salami sandwich -> DNA; Notarbartolo 10 yrs; loot never found.
// Louvre, Oct 19 2025: crown jewels (~EUR 88M) taken in ~7 minutes using a truck-mounted furniture lift; Eugenie's crown dropped; arrests within about a week, DNA traces.
// Bellagio, Dec 2010: Anthony Carleo, ~$1.5M in chips incl. $25,000 chips; caught Feb 2011 trying to sell chips (online / poker room).
// Lufthansa, JFK Dec 1978: ~$5.8M; Jimmy Burke had most of the crew killed in the months after.
// Bank Secrecy Act: banks report cash over $10,000; splitting deposits to dodge it (structuring, 31 U.S.C. 5324) is its own crime.
// D.B. Cooper, Nov 1971, $200,000: the only unsolved U.S. airline hijacking; FBI ended active investigation 2016.
// Police pursuits: SF Chronicle investigation counted 3,300+ deaths in U.S. police chases 2017-2022.
// Automatic license plate readers (e.g. Flock) in thousands of U.S. cities.

export const BEATS = [
  // HOOK
  {text: 'In GTA, a heist goes like this. Four friends, a drill, a helicopter, and twenty million dollars by dinner.', v: {a: {img: 'e4_game', call: 'THE GAME VERSION'}, type: 'art'}},
  {text: 'Every heist in GTA is based on something real people have actually tried. The bank job. The jewel store. The vault drill. The casino. The armored truck.', v: {a: {img: 'e4_lineup', call: 'EVERY GTA HEIST…'}, type: 'art'}},
  {text: 'So I went through the real ones. Eight GTA-style heists that actually happened, how much they got, and the tiny mistake that got each of them caught.', v: {a: {img: 'e4_plan', call: '…HAPPENED IN REAL LIFE', color: '#ffd23f'}, type: 'art'}},
  {text: 'Every time real life leaves a clue the game doesn’t, it goes on the board.', v: {a: {bg: 'bg_whiteboard'}, type: 'paperBig', big: 'CLUES: 0', sub: 'every way real life catches you'}},
  {text: 'And at the end, I’ll show you the one person in fifty years who actually got away with it. Kind of.', v: {a: {img: 'e4_mystery', call: 'THE ONE WHO GOT AWAY'}, type: 'art'}},

  // STEP 1: TARGET
  {text: 'Heist number one. The bank job. It’s the first heist in almost every game.', v: {a: {bg: 'bg_whiteboard'}, type: 'paperBig', big: 'HEIST 1', sub: 'the bank job'}},
  {text: 'Here’s the first problem. Real bank robberies are disappearing.', v: {a: {img: 'e4_emptybank', call: 'BANK ROBBERIES: VANISHING'}, type: 'art'}},
  {text: 'They’re down more than eighty percent in twenty years. The FBI counted about twelve hundred in all of 2023, the fewest in decades.', v: {a: {bg: 'bg_whiteboard'}, type: 'counter', to: 1263, prefix: '', sub: 'U.S. bank robberies in 2023 (FBI)'}},
  {text: 'Because criminals did the math before we did. And the math is bad.', v: {a: {img: 'e4_math', call: 'THE MATH IS BAD'}, type: 'art'}},
  {text: 'The average bank robbery gets a few thousand dollars. Not millions. A few grand. Tellers keep very little cash in the drawer, on purpose.', v: {a: {img: 'e4_drawer', call: 'AVG TAKE: A FEW GRAND', color: '#ffd23f'}, type: 'art'}},
  {text: 'And bank robbery is one of the most solved crimes in America. Police clear about six in ten. For burglary, it’s closer to one in seven.', v: {a: {bg: 'bg_whiteboard'}, type: 'bars', items: [{name: 'bank robbery', v: 60, label: '~60%', color: '#d94f3d'}, {name: 'burglary', v: 14, label: '~14%', color: '#4caf6e'}]}},
  {text: 'Think about that. Robbing a bank is about four times more likely to get you caught than breaking into a house.', v: {a: {img: 'e4_compare', call: '4x MORE LIKELY TO BE CAUGHT'}, type: 'art'}},

  // STEP 2: INSIDE
  {text: 'In the game, the cameras are something you shoot out. In real life, a bank can have a dozen of them, in high definition, recording your face from every side before you reach the counter.', v: {a: {img: 'e4_cameras', call: 'CLUE 1: YOUR FACE', color: '#ffd23f'}, type: 'art'}},
  {text: 'Then there’s the teller. A trained witness, standing three feet away, who was taught exactly what to remember about you.', v: {a: {img: 'e4_teller', call: 'CLUE 2: A TRAINED WITNESS'}, type: 'art'}},
  {text: 'And the money itself is a trap. Tellers slip a dye pack into the bag. It looks like a normal stack of bills.', v: {a: {img: 'e4_dyepack', call: 'CLUE 3: THE DYE PACK'}, type: 'art'}},
  {text: 'Seconds after you walk out the door, it explodes. Red dye, tear gas, and a cloud that stains the cash, your hands, and your car.', v: {a: {img: 'e4_dyeboom', call: 'BOOM', color: '#ff4d4d'}, type: 'art'}},
  {text: 'Some banks skip the dye and hide a GPS tracker in the stack instead. So you don’t even know it’s there. You just drive the police to your house.', v: {a: {img: 'e4_gps', call: 'CLUE 4: GPS IN THE CASH'}, type: 'art'}},
  {text: 'Four clues, and you haven’t left the parking lot.', v: {a: {bg: 'bg_whiteboard'}, type: 'paperBig', big: 'CLUES: 4', sub: 'still in the parking lot', color: '#d94f3d'}},

  // STEP 3: GETAWAY
  {text: 'And every heist needs a getaway. This is where the game lies the most.', v: {a: {bg: 'bg_whiteboard'}, type: 'paperBig', big: 'THE GETAWAY', sub: 'where the game lies the most'}},
  {text: 'In the game, you lose the cops in thirty seconds by driving through an alley.', v: {a: {img: 'e4_alley', call: 'IN THE GAME: 30 SECONDS'}, type: 'art'}},
  {text: 'In real life, thousands of American cities now have license plate cameras on their streets. Every car that passes gets its plate logged, with a time and a place.', v: {a: {img: 'e4_plates', call: 'CLUE 5: EVERY PLATE LOGGED', color: '#ffd23f'}, type: 'art'}},
  {text: 'Stolen car? Fake plates? The cameras log the car’s make, color, even the dent on the bumper. Police search for “silver sedan, roof rack,” and get a map.', v: {a: {img: 'e4_map', call: 'SEARCH: SILVER SEDAN'}, type: 'art'}},
  {text: 'And if they do chase you, a radio is faster than any car. The helicopter doesn’t need to catch you. It just needs to watch you until you run out of gas.', v: {a: {img: 'e4_heli', call: 'CLUE 6: THE HELICOPTER'}, type: 'art'}},
  {text: 'Real chases also don’t end like the game. A newspaper investigation counted more than three thousand people killed in police chases in six years.', v: {a: {bg: 'bg_whiteboard'}, type: 'counter', to: 3300, prefix: '', sub: 'killed in U.S. police chases, 2017 to 2022'}},
  {text: 'There is no respawn at the hospital with a small fee.', v: {a: {img: 'e4_norespawn', call: 'NO RESPAWN', color: '#ff4d4d'}, type: 'art'}},

  // STEP 4: GO BIGGER
  {text: 'Heist number two. The jewel job. Banks are a bad deal, so the game sends you after diamonds. So did these guys.', v: {a: {bg: 'bg_whiteboard'}, type: 'paperBig', big: 'HEIST 2', sub: 'the jewel job'}},
  {text: 'In 2003, a crew in Belgium pulled off what might be the biggest diamond heist ever. The Antwerp Diamond Centre. About a hundred million dollars.', v: {a: {img: 'e4_antwerp', call: 'ANTWERP, 2003: ~$100M'}, type: 'art'}},
  {text: 'They beat a vault with ten layers of security. Heat sensors, motion sensors, a magnetic field, a combination lock with a hundred million possible codes.', v: {a: {img: 'e4_vault', call: '10 LAYERS OF SECURITY'}, type: 'art'}},
  {text: 'They got in, emptied a hundred and twenty-three safe deposit boxes, and walked out. A perfect heist.', v: {a: {img: 'e4_boxes', call: '123 BOXES. PERFECT.', color: '#ffd23f'}, type: 'art'}},
  {text: 'Then, on the drive away, one of them dumped the trash bags with their gear in a forest by the highway.', v: {a: {img: 'e4_trash', call: 'THE TRASH BAGS'}, type: 'art'}},
  {text: 'A local man found them. Inside were receipts, video tapes, and a half-eaten salami sandwich.', v: {a: {img: 'e4_sandwich', call: 'CLUE 7: A SANDWICH', color: '#ffd23f'}, type: 'art'}},
  {text: 'The sandwich had DNA on it. The ringleader got ten years. A hundred million dollar heist, beaten by lunch.', v: {a: {img: 'e4_dna', call: 'BEATEN BY LUNCH'}, type: 'art'}},
  {text: 'And it still happens. In October 2025, thieves robbed the Louvre in Paris. They used a furniture lift on a truck, cut into a gallery, and took the French crown jewels in about seven minutes.', v: {a: {img: 'e4_louvre', call: 'THE LOUVRE: 7 MINUTES'}, type: 'art'}},
  {text: 'On the way out, they dropped a crown in the street. Police had suspects in custody within about a week. They left DNA behind too.', v: {a: {img: 'e4_crown', call: 'CLUE 8: DNA, AGAIN'}, type: 'art'}},
  {text: 'In the game, nobody leaves DNA. In real life, you shed thousands of skin cells a minute. You can’t not leave a trace.', v: {a: {img: 'e4_skin', call: 'YOU CAN’T NOT LEAVE A TRACE', color: '#ffd23f'}, type: 'art'}},

  // HEIST 3: VAULT DRILL
  {text: 'Heist number three. The vault drill.', v: {a: {bg: 'bg_whiteboard'}, type: 'paperBig', big: 'HEIST 3', sub: 'the vault drill'}},
  {text: 'In 2015, over Easter weekend, a crew broke into a safe deposit vault in Hatton Garden, London’s jewelry district.', v: {a: {img: 'e4_hatton', call: 'HATTON GARDEN, 2015'}, type: 'art'}},
  {text: 'They climbed down an elevator shaft, and drilled straight through half a meter of concrete with a diamond-tipped drill. Then they crawled through the hole and emptied the boxes.', v: {a: {img: 'e4_drill', call: 'DRILLED THROUGH THE WALL', color: '#ffd23f'}, type: 'art'}},
  {text: 'Around fourteen million pounds in jewels, gold and cash. And here’s the twist. The crew were pensioners. The ringleader was seventy-six years old.', v: {a: {img: 'e4_pensioners', call: 'THE RINGLEADER: AGE 76'}, type: 'art'}},
  {text: 'They got caught the boring way. Cameras picked up one of their cars, a white Mercedes, near the scene. Police bugged their cars and recorded them bragging about the job.', v: {a: {img: 'e4_bugged', call: 'CLUE 9: THE BUGGED CAR', color: '#ffd23f'}, type: 'art'}},
  {text: 'About six weeks after the heist, they were all under arrest. In the game, your crew stays quiet. In real life, they can’t stop talking about it.', v: {a: {img: 'e4_arrest', call: '6 WEEKS LATER'}, type: 'art'}},

  // HEIST 4: TUNNEL
  {text: 'Heist number four. The tunnel. Brazil, 2005.', v: {a: {bg: 'bg_whiteboard'}, type: 'paperBig', big: 'HEIST 4', sub: 'the tunnel'}},
  {text: 'A gang rented a house near the Central Bank in Fortaleza, and opened a fake business selling artificial grass. That explained all the dirt they were hauling out.', v: {a: {img: 'e4_grass', call: 'A FAKE GRASS COMPANY'}, type: 'art'}},
  {text: 'For three months, they dug. A tunnel about eighty meters long, with lights and air conditioning, straight under the vault.', v: {a: {img: 'e4_tunnel', call: '80 METERS OF TUNNEL', color: '#ffd23f'}, type: 'art'}},
  {text: 'Over one weekend, they took about seventy million dollars in cash. More than three tons of bills.', v: {a: {img: 'e4_tons', call: '~$70M. 3+ TONS OF CASH'}, type: 'art'}},
  {text: 'Then some of them went car shopping, and paid cash for a whole row of new cars. Police stopped the truck hauling those cars, and found money hidden inside.', v: {a: {img: 'e4_cars', call: 'CLUE 10: CASH FOR CARS', color: '#ffd23f'}, type: 'art'}},
  {text: 'Dozens of people were convicted. Most of the money was never found. And some of the gang got kidnapped by other criminals who wanted a cut.', v: {a: {img: 'e4_kidnap', call: 'OTHER CRIMINALS WANTED A CUT'}, type: 'art'}},

  // STEP 5: CASINO
  {text: 'Heist number five. The casino. Every heist game has one.', v: {a: {bg: 'bg_whiteboard'}, type: 'paperBig', big: 'HEIST 5', sub: 'the casino'}},
  {text: 'In 2010, a man in a motorcycle helmet walked into the Bellagio in Las Vegas, pulled a gun at a craps table, and grabbed about one and a half million dollars in chips.', v: {a: {img: 'e4_bellagio', call: 'BELLAGIO: $1.5M IN CHIPS'}, type: 'art'}},
  {text: 'He got away on a motorcycle. He did it. So what went wrong?', v: {a: {img: 'e4_bike', call: 'HE GOT AWAY…'}, type: 'art'}},
  {text: 'Casino chips are only money inside the casino. And the big ones, twenty-five thousand dollar chips, are so rare the casino knows who should have them. Walk up to cash one, and they know where it came from.', v: {a: {img: 'e4_chip', call: 'CLUE 11: TRACKED CHIPS', color: '#ffd23f'}, type: 'art'}},
  {text: 'So he had a million and a half dollars he couldn’t spend. He tried to sell the chips online, at a discount, to strangers. He got caught about two months later.', v: {a: {img: 'e4_online', call: 'CAUGHT: 2 MONTHS LATER'}, type: 'art'}},

  // HEIST 6: ARMORED TRUCK DEPOT
  {text: 'Heist number six. The armored truck job.', v: {a: {bg: 'bg_whiteboard'}, type: 'paperBig', big: 'HEIST 6', sub: 'the armored truck job'}},
  {text: 'In 1997, a crew hit the Dunbar Armored depot in Los Angeles and took about nineteen million dollars. The biggest cash robbery in American history at the time.', v: {a: {img: 'e4_dunbar', call: 'DUNBAR, 1997: ~$19M'}, type: 'art'}},
  {text: 'They didn’t break in. They had an inside man. A safety inspector at the company, who knew where every camera was, and took the recording tapes on the way out.', v: {a: {img: 'e4_inside', call: 'THE INSIDE MAN', color: '#ffd23f'}, type: 'art'}},
  {text: 'Perfect. Except cash from a depot comes wrapped in paper bands with the company’s name printed on them.', v: {a: {img: 'e4_bands', call: 'THE MONEY BANDS'}, type: 'art'}},
  {text: 'One of the crew paid for something with cash still wrapped in a Dunbar band. That was the thread. It took a couple of years, but almost the whole crew went to prison. The inside man got twenty-four years.', v: {a: {img: 'e4_band_clue', call: 'CLUE 12: ONE PAPER BAND', color: '#ffd23f'}, type: 'art'}},

  // STEP 6: CASH OUT
  {text: 'Which brings us to the part every game skips. Spending the money.', v: {a: {bg: 'bg_whiteboard'}, type: 'paperBig', big: 'CASHING OUT', sub: 'the part every game skips'}},
  {text: 'Say you have a bag of cash. You can’t deposit it. Banks have to report any cash deposit over ten thousand dollars to the government.', v: {a: {img: 'e4_deposit', call: 'CLUE 13: $10K REPORTS'}, type: 'art'}},
  {text: 'So you split it up into smaller deposits? That has a name. Structuring. It’s its own federal crime, even if the money were clean.', v: {a: {bg: 'bg_report'}, type: 'doc', title: 'Structuring · 31 U.S.C. § 5324', line: 'splitting cash deposits to avoid the $10,000 report is a crime on its own', source: 'Bank Secrecy Act'}},
  {text: 'And if you just spend it? A new car, a watch, cash, while you have no job. That is exactly what investigators look for.', v: {a: {img: 'e4_spend', call: 'CLUE 14: SUDDENLY RICH'}, type: 'art'}},
  {text: 'In the game, the money goes straight into your account. In real life, getting the money is the easy part. Spending it is how most of them get caught.', v: {a: {img: 'e4_trap', call: 'THE MONEY IS THE TRAP', color: '#ff4d4d'}, type: 'art'}},

  // STEP 7: THE CREW
  {text: 'Heist number seven. The airport job. And it’s where the game gets your crew completely backwards.', v: {a: {bg: 'bg_whiteboard'}, type: 'paperBig', big: 'HEIST 7', sub: 'the airport job'}},
  {text: 'In 1978, a crew robbed the Lufthansa cargo building at JFK airport. About six million dollars in cash and jewels. The biggest cash robbery in America at the time.', v: {a: {img: 'e4_jfk', call: 'JFK, 1978: ~$6M'}, type: 'art'}},
  {text: 'The police were never the problem. The boss decided that every person who knew could talk. So over the next few months, most of the crew turned up dead.', v: {a: {img: 'e4_crew', call: 'THE CREW DISAPPEARED'}, type: 'art'}},
  {text: 'Every person you bring in is another person who can talk, brag, or make a deal. And when one of them gets arrested, the first offer they hear is: tell us about your friends.', v: {a: {img: 'e4_deal', call: 'CLUE 15: YOUR FRIENDS', color: '#ffd23f'}, type: 'art'}},
  {text: 'In the game, your crew splits the money and goes home. In real life, the crew is the biggest risk you have.', v: {a: {bg: 'bg_whiteboard'}, type: 'paperBig', big: 'CLUES: 15', sub: 'and we never fired a shot', color: '#d94f3d'}},

  // HEIST 8: HACKER
  {text: 'Heist number eight. The hacker job. The newest kind of heist doesn’t need a mask at all.', v: {a: {bg: 'bg_whiteboard'}, type: 'paperBig', big: 'HEIST 8', sub: 'the hacker job'}},
  {text: 'In 2016, hackers broke into the central bank of Bangladesh, and sent fake transfer orders to the Federal Reserve Bank of New York, asking for almost a billion dollars.', v: {a: {img: 'e4_hacker', call: 'ASKED FOR ~$1 BILLION'}, type: 'art'}},
  {text: 'Most of it got stopped. And one twenty million dollar transfer got stopped because the hackers spelled the word foundation wrong.', v: {a: {img: 'e4_typo', call: 'CLUE 16: A TYPO', color: '#ffd23f'}, type: 'art'}},
  {text: 'They still got away with about eighty-one million, laundered through casinos in the Philippines. And the FBI says the hackers worked for North Korea.', v: {a: {img: 'e4_korea', call: 'THE FBI: NORTH KOREA'}, type: 'art'}},
  {text: 'So the most successful heist in this video was pulled off by a government. You are not a government.', v: {a: {img: 'e4_gov', call: 'YOU ARE NOT A GOVERNMENT', color: '#ffd23f'}, type: 'art'}},

  // PENALTY
  {text: 'So what happens when you get caught? Bank robbery is federal. Up to twenty years. Twenty-five if you had a weapon.', v: {a: {bg: 'bg_report'}, type: 'doc', title: 'Bank Robbery · 18 U.S.C. § 2113', line: 'up to 20 years; up to 25 with a dangerous weapon', source: 'United States Code'}},
  {text: 'For a few thousand dollars. That works out to something like a few hundred dollars for every year of your life.', v: {a: {img: 'e4_years', call: 'A FEW HUNDRED $ PER YEAR'}, type: 'art'}},

  // THE ONE WHO GOT AWAY
  // UNSOLVED
  {text: 'There’s one more heist that’s never been solved. In 1990, two men dressed as police officers talked their way into a Boston museum at one in the morning.', v: {a: {img: 'e4_gardner', call: 'BOSTON, 1990'}, type: 'art'}},
  {text: 'They tied up the guards and walked out with thirteen works of art, worth about five hundred million dollars. Nobody has ever been charged, and none of it has been found. The empty frames still hang on the wall.', v: {a: {img: 'e4_frames', call: '~$500M. NEVER FOUND.', color: '#ffd23f'}, type: 'art'}},
  {text: 'But that’s the catch. A famous painting can’t be sold. Every buyer, every auction house knows exactly what it is. So the biggest art theft in history might be sitting in a basement, worth nothing to anyone.', v: {a: {img: 'e4_basement', call: 'WORTH NOTHING'}, type: 'art'}},
  {text: 'But I promised you the one who got away.', v: {a: {img: 'e4_mystery', call: 'THE ONE WHO GOT AWAY'}, type: 'art'}},
  {text: 'In 1971, a man in a suit and a clip-on tie bought a plane ticket under the name Dan Cooper. Mid-flight, he told a flight attendant he had a bomb.', v: {a: {img: 'e4_cooper', call: 'D.B. COOPER, 1971'}, type: 'art'}},
  {text: 'He got two hundred thousand dollars and four parachutes, and at night, over the forests of Washington State, he jumped out the back of a jet.', v: {a: {img: 'e4_jump', call: 'HE JUMPED', color: '#ffd23f'}, type: 'art'}},
  {text: 'He was never found. It’s the only unsolved airline hijacking in American history. The FBI gave up the active search in 2016.', v: {a: {img: 'e4_unsolved', call: 'NEVER FOUND'}, type: 'art'}},
  {text: 'But here’s the catch. In 1980, a kid found some of the money, rotting in the sand by a river. Most investigators think Cooper never made it to the ground alive.', v: {a: {img: 'e4_sand', call: 'THE MONEY TURNED UP'}, type: 'art'}},
  {text: 'So the one man in fifty years who truly got away with it probably got away with it by dying in the woods.', v: {a: {img: 'e4_woods', call: '“GOT AWAY”', color: '#ff4d4d'}, type: 'art'}},

  // END
  {text: 'That’s the real difference between the game and real life. In the game, the heist is the hard part. In real life, the heist is the easy part. Everything after it is what gets you.', v: {a: {img: 'e4_compare2', call: 'THE HEIST IS THE EASY PART'}, type: 'art'}},
  {text: 'So play the game. It’s a great game. The respawn button is the best part of it.', v: {a: {img: 'e4_controller', call: 'PLAY THE GAME', color: '#ffd23f'}, type: 'art'}},
  {text: 'And if you want the numbers on getting away with any crime at all, I ranked them in the first video. Spoiler: the house usually wins.', v: {a: {img: 'bg_briefing', call: 'WATCH NEXT:'}, type: 'art'}},
];
export {withTiming} from '../ep01/timeline.js';
