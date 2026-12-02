import {BEATS} from '../src/ep01/timeline.js';
BEATS.forEach((b, i) => console.log(i, b.v.type, '|', b.text.slice(0, 95)));
