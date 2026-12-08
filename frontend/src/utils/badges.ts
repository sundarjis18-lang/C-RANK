export interface QuestBadgeInfo {
  id: number;
  title: string;
  image: string;
  difficulty: string;
  points: number;
  description: string;
}

export const QUEST_BADGES: Record<number, QuestBadgeInfo> = {
  1: {
    id: 1,
    title: 'NUMBER DETECTIVE',
    image: '/badges/badge_01.png',
    difficulty: 'Beginner',
    points: 100,
    description: 'If-else positive, negative, and zero checks repaired in C.'
  },
  2: {
    id: 2,
    title: 'THE BIGGER WINNER',
    image: '/badges/badge_02.png',
    difficulty: 'Beginner',
    points: 100,
    description: 'Relational operators and equality comparison synchronized.'
  },
  3: {
    id: 3,
    title: 'LEAP YEAR CHECK',
    image: '/badges/badge_03.png',
    difficulty: 'Beginner',
    points: 100,
    description: 'Logical operators and leap year rules debugged.'
  },
  4: {
    id: 4,
    title: 'THE SUM MISSION',
    image: '/badges/badge_04.png',
    difficulty: 'Beginner',
    points: 100,
    description: 'For loop summation and accumulator initialization fixed.'
  },
  5: {
    id: 5,
    title: 'FACTORIAL FAILURE',
    image: '/badges/badge_05.png',
    difficulty: 'Beginner',
    points: 100,
    description: 'Loop range and multiplication factorial logic repaired.'
  },
  6: {
    id: 6,
    title: 'DIGIT SUM PUZZLE',
    image: '/badges/badge_06.png',
    difficulty: 'Beginner',
    points: 100,
    description: 'While loop digit extraction with modulus and division restored.'
  },
  7: {
    id: 7,
    title: 'REVERSE THE CODE',
    image: '/badges/badge_07.png',
    difficulty: 'Beginner',
    points: 100,
    description: 'Digit reversal loop and place-value shifting repaired.'
  },
  8: {
    id: 8,
    title: 'VOWEL HUNTER',
    image: '/badges/badge_08.png',
    difficulty: 'Beginner',
    points: 100,
    description: 'Character input and vowel/consonant matching fixed.'
  },
  9: {
    id: 9,
    title: 'ARRAY MINIMUM HUNT',
    image: '/badges/badge_09.png',
    difficulty: 'Beginner',
    points: 100,
    description: '1D array traversal and minimum element comparison fixed.'
  },
  10: {
    id: 10,
    title: 'THE PASS OR FAIL MISSION',
    image: '/badges/badge_10.png',
    difficulty: 'Beginner',
    points: 100,
    description: 'All C arrays, loops, average, and pass/fail checks stabilized!'
  }
};
