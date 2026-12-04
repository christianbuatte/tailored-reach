// THE REAL ODDS, Ep. 02: the burglary math. Same beat format as ep01.
// Numbers: FBI 2025 clearance 17.4% (burglary), BJS NCVS (<half reported),
// older state-court data (~2/3 convicted, ~half of those to prison),
// BJS 2014 recidivism (82.1% of property offenders rearrested within 5 yrs),
// NIJ/Urban Institute DNA Field Experiment (2008).
// Per break-in arrest odds: 0.43 x 0.174 = ~7.5%. Caught at least once after n:
// 1 - 0.925^n -> 5: 32%, 10: 54%, 20: 79%, 50: 98%.
const pts = [[0, 0], [0.1, 32], [0.2, 54], [0.4, 79], [1, 98]];

export const BEATS = [
  // HOOK
  {text: 'On paper, burglary is one of the easiest crimes in America to get away with.', v: {a: {img: 'e2_house', call: 'EASY TO GET AWAY WITH?'}, type: 'art'}},
  {text: 'Out of every hundred break-ins, only about two or three end with anyone going to prison.', v: {a: {bg: 'bg_whiteboard'}, type: 'dots', from: 100, to: 3, red: true, label: '2–3', sub: 'end in prison'}},
  {text: 'So why do almost all burglars end up getting caught anyway?', v: {a: {img: 'bur_twist', call: 'SO WHY DO THEY GET CAUGHT?'}, type: 'art'}},
  {text: 'It comes down to one piece of math that most of them never do.', v: {a: {img: 'e2_math', call: 'ONE PIECE OF MATH', color: '#ffd23f'}, type: 'art'}},

  // RAY
  {text: 'Meet Ray. Ray is made up. Every number in this video is real.', v: {a: {img: 'e2_ray_intro', call: 'MEET RAY', sub: 'fictional guy. real numbers.'}, type: 'art'}},
  {text: 'He’s twenty-four, he owes his landlord three grand by Friday, and tonight he’s thinking about breaking into his first house.', v: {a: {img: 'e2_rent', call: '$3,000 BY FRIDAY', color: '#ffd23f'}, type: 'art'}},
  {text: 'So let’s give Ray a hundred break-ins, and see what happens to them.', v: {a: {bg: 'bg_whiteboard'}, type: 'dots', from: 100, to: 100, label: '100', sub: 'break-ins'}},

  // NOBODY CALLS
  {text: 'The first thing working in Ray’s favor has nothing to do with the police.', v: {a: {img: 'e2_ray_smug', call: 'ADVANTAGE #1'}, type: 'art'}},
  {text: 'Most of the time, nobody even calls them. Government surveys find fewer than half of burglaries ever get reported.', v: {a: {bg: 'bg_whiteboard'}, type: 'dots', from: 100, to: 43, label: '43', sub: 'get reported'}},
  {text: 'People figure nothing big was taken, or that the cops won’t do anything anyway.', v: {a: {img: 'e2_shrug', call: '"WHY BOTHER?"'}, type: 'art'}},
  {text: 'So more than half of Ray’s break-ins never even become a case.', v: {a: {img: 'e2_files', call: 'NEVER EVEN A CASE'}, type: 'art'}},

  // THE COPS
  {text: 'Now, the ones that do get reported.', v: {a: {img: 'e2_phone', call: 'THE ONES THAT GET REPORTED'}, type: 'art'}},
  {text: 'In 2025, police solved about seventeen percent of the burglaries reported to them. Out of Ray’s hundred, that’s about seven arrests.', v: {a: {bg: 'bg_whiteboard'}, type: 'dots', from: 43, to: 7, label: '7', sub: 'end in an arrest'}},
  {text: 'Why so low? Look at it from the detective’s side.', v: {a: {img: 'det_desk', call: 'THE DETECTIVE’S SIDE'}, type: 'art'}},
  {text: 'A burglary usually happens when nobody’s home. So there’s no witness, no face, no description.', v: {a: {img: 'e2_empty', call: 'NO WITNESS'}, type: 'art'}},
  {text: 'And it lands in the same pile as the assaults, robberies and shootings that came in that same week. A missing laptop goes to the bottom.', v: {a: {img: 'e2_pile', call: 'BOTTOM OF THE PILE', color: '#ff4d4d'}, type: 'art'}},
  {text: 'Compare that to bank robbery, where police solve more than half. Cameras, tellers who saw your face, dye packs, and the FBI.', v: {a: {bg: 'bg_whiteboard'}, type: 'bars', items: [{name: 'bank robbery', v: 58, label: '~58%', color: '#4caf6e'}, {name: 'burglary', v: 17, label: '17%', color: '#c8372d'}]}},
  {text: 'It’s the same rule from the last video. When there’s a witness or a relationship, crimes get solved. A burglary usually has neither.', v: {a: {bg: 'bg_whiteboard'}, type: 'rule'}},

  // HOW CASES REALLY GET SOLVED
  {text: 'And there’s a reason that matters so much. Back in the seventies, the RAND Corporation did a huge study on how crimes actually get solved.', v: {a: {img: 'e2_rand', call: 'RAND STUDY, 1975'}, type: 'art'}},
  {text: 'It mostly wasn’t detectives piecing together clues, like on TV.', v: {a: {img: 'e2_tv', call: 'NOT LIKE ON TV'}, type: 'art'}},
  {text: 'The biggest factor was what the victim told the first officer who showed up. A name, a car, a face. If that’s missing on day one, most cases never get solved at all.', v: {a: {img: 'e2_patrol', call: 'DAY ONE DECIDES IT', color: '#ffd23f'}, type: 'art'}},
  {text: 'And a burglary victim usually has nothing to tell. They weren’t even home.', v: {a: {img: 'e2_blank', call: 'NOTHING TO TELL'}, type: 'art'}},

  // COURT
  {text: 'And an arrest isn’t prison.', v: {a: {img: 'm_court', call: 'ARREST ≠ PRISON'}, type: 'art'}},
  {text: 'In older court data, about two-thirds of burglary arrests ended in a conviction, and roughly half of those went to prison.', v: {a: {bg: 'bg_whiteboard'}, type: 'dots', from: 7, to: 3, red: true, label: '2–3', sub: 'go to prison'}},
  {text: 'A hundred break-ins. Two or three prison sentences.', v: {a: {img: 'e2_count', call: '100 → 2 OR 3', color: '#7ee081'}, type: 'art'}},
  {text: 'That’s the number Ray is betting on. And it’s exactly where he gets it wrong.', v: {a: {img: 'bur_twist', call: 'WHERE HE GETS IT WRONG', color: '#ff4d4d'}, type: 'art'}},

  // THE TRAP
  {text: 'Those odds are for one break-in. Nobody does just one.', v: {a: {img: 'e2_again', call: 'NOBODY DOES JUST ONE'}, type: 'art'}},
  {text: 'Every time Ray breaks in, he has roughly a seven percent chance of getting arrested. And it doesn’t reset.', v: {a: {img: 'e2_dice', call: '~7% EVERY TIME', color: '#ffd23f'}, type: 'art'}},
  {text: 'It’s like rolling a die that comes up handcuffs about one time in fourteen. One roll, you’re probably fine. But he keeps rolling.', v: {a: {img: 'e2_roll', call: '1 IN 14', sub: 'every single roll'}, type: 'art'}},

  {text: 'And the stuff he takes has to go somewhere.', v: {a: {img: 'e2_sack', call: 'THE STUFF HAS TO GO SOMEWHERE'}, type: 'art'}},
  {text: 'In most states, pawn shops have to record who sold them each item, and pass it to police. A lot of departments can search those records from their desk.', v: {a: {img: 'e2_pawn', call: 'PAWN SHOPS REPORT TO POLICE'}, type: 'art'}},
  {text: 'So every time Ray sells something, that’s another roll.', v: {a: {img: 'e2_dice', call: 'ANOTHER ROLL', color: '#ffd23f'}, type: 'art'}},
  {text: 'After five break-ins, the odds he’s been caught at least once are about one in three.', v: {a: {bg: 'bg_whiteboard'}, type: 'line', pts: pts.slice(0, 2), labels: [{i: 1, text: '5: ~1 in 3'}], dur: 1}},
  {text: 'After ten, it’s a coin flip.', v: {a: {bg: 'bg_whiteboard'}, type: 'line', pts: pts.slice(0, 3), labels: [{i: 2, text: '10: coin flip'}], dur: 1}},
  {text: 'After twenty, about four in five.', v: {a: {bg: 'bg_whiteboard'}, type: 'line', pts: pts.slice(0, 4), labels: [{i: 3, text: '20: ~80%'}], dur: 1}},
  {text: 'And by fifty, it’s basically certain.', v: {a: {bg: 'bg_whiteboard'}, type: 'line', pts, labels: [{i: 4, text: '50: 98%'}], dur: 1.4, note: 'rough math: assumes each break-in is independent'}},
  {text: 'And people who steal don’t stop at five. A big government study followed prisoners released in thirty states, and property offenders had the highest rearrest rate of anyone. About eight in ten were arrested again within five years.', v: {a: {bg: 'bg_report'}, type: 'doc', title: 'BJS · Recidivism of Prisoners Released in 30 States', line: 'property offenders: 82.1% rearrested within 5 years', source: 'Bureau of Justice Statistics, 2014'}},
  {text: 'And when police finally do catch a burglar, it’s rarely for just one house. In the FBI’s own counting, one arrest can clear a whole stack of break-ins at once.', v: {a: {img: 'e2_map', call: 'ONE ARREST. MANY HOUSES.'}, type: 'art'}},
  {text: 'So Ray was never really getting away with it. He was getting away with it so far.', v: {a: {img: 'e2_sofar', call: 'SO FAR', color: '#ffd23f'}, type: 'art'}},
  {text: 'Not if. When.', v: {a: {img: 'e2_arrest', call: 'NOT IF. WHEN.', color: '#ff4d4d'}, type: 'art'}},

  // DNA
  {text: 'And police are getting better at this. In a federal experiment, five cities started collecting DNA at burglaries, not just murders.', v: {a: {img: 'e2_dna', call: 'DNA AT BURGLARIES'}, type: 'art'}},
  {text: 'Compared to the usual investigation, they identified more than twice as many suspects, and arrested twice as many.', v: {a: {img: 'e2_dna2', call: '2X THE ARRESTS', color: '#7ee081'}, type: 'art'}},
  {text: 'That’s what happens when burglary stops sitting at the bottom of the pile.', v: {a: {img: 'e2_pile_top', call: 'TOP OF THE PILE', color: '#7ee081'}, type: 'art'}},

  // YOUR HOUSE
  {text: 'Which is why, if it ever happens to you, report it. Even if nothing valuable was taken.', v: {a: {img: 'e2_victim_call', call: 'REPORT IT', color: '#ffd23f'}, type: 'art'}},

  {text: 'And take a minute to write down the serial numbers on your expensive stuff. If it ever turns up at a pawn shop, that’s how it finds its way back to you.', v: {a: {img: 'e2_serial', call: 'WRITE DOWN SERIAL NUMBERS', color: '#7ee081'}, type: 'art'}},
  {text: 'When they finally catch someone like Ray, they can only connect him to the houses that were reported. If you never called, your house isn’t on the map.', v: {a: {img: 'e2_map_dark', call: 'OR YOURS ISN’T ON THE MAP'}, type: 'art'}},

  // END
  {text: 'So, two or three out of a hundred break-ins end in prison. It sounds like great odds, until you remember almost nobody plays them just once.', v: {a: {img: 'e2_wall', call: 'NOBODY PLAYS ONCE', color: '#ff4d4d'}, type: 'art'}},
  {text: 'And if you want to see where burglary ranks against every other crime, the last video ranked all of them by how often police actually solve them.', v: {a: {img: 'bg_briefing', call: 'WATCH NEXT:', sub: 'every crime, ranked by how often it’s solved'}, type: 'art'}},
];
export {withTiming} from '../ep01/timeline.js';
