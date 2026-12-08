// Quest Badge Mapping for all 10 C-RANK Debugging Challenges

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
    title: 'Code Rookie',
    image: '/badges/badge_01.png?v=crank3',
    difficulty: 'Beginner',
    points: 100,
    description: 'If-else positive, negative, and zero checks repaired in C.'
  },
  2: {
    id: 2,
    title: 'Bug Hunter',
    image: '/badges/badge_02.png?v=crank3',
    difficulty: 'Beginner',
    points: 100,
    description: 'Relational operators and equality comparison synchronized.'
  },
  3: {
    id: 3,
    title: 'Logic Master',
    image: '/badges/badge_03.png?v=crank3',
    difficulty: 'Beginner',
    points: 100,
    description: 'Logical operators and leap year rules debugged.'
  },
  4: {
    id: 4,
    title: 'Loop Legend',
    image: '/badges/badge_04.png?v=crank3',
    difficulty: 'Beginner',
    points: 100,
    description: 'For loop summation and accumulator initialization fixed.'
  },
  5: {
    id: 5,
    title: 'Array Ace',
    image: '/badges/badge_05.png?v=crank3',
    difficulty: 'Beginner',
    points: 100,
    description: 'Loop range and multiplication factorial logic repaired.'
  },
  6: {
    id: 6,
    title: 'Syntax Slayer',
    image: '/badges/badge_06.png?v=crank3',
    difficulty: 'Beginner',
    points: 100,
    description: 'While loop digit extraction with modulus and division restored.'
  },
  7: {
    id: 7,
    title: 'Perfect Solver',
    image: '/badges/badge_07.png?v=crank3',
    difficulty: 'Beginner',
    points: 100,
    description: 'Digit reversal loop and place-value shifting repaired.'
  },
  8: {
    id: 8,
    title: 'No Hint Needed',
    image: '/badges/badge_08.png?v=crank3',
    difficulty: 'Beginner',
    points: 100,
    description: 'Character input and vowel/consonant matching fixed.'
  },
  9: {
    id: 9,
    title: 'C-RANK Champion',
    image: '/badges/badge_09.png?v=crank3',
    difficulty: 'Beginner',
    points: 100,
    description: '1D array traversal and minimum element comparison fixed.'
  },
  10: {
    id: 10,
    title: 'Ultimate Debugger',
    image: '/badges/badge_10.png?v=crank3',
    difficulty: 'Beginner',
    points: 100,
    description: 'All C arrays, loops, average, and pass/fail checks stabilized!'
  }
};
