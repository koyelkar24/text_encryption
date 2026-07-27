export const LEVELS = [
  {
    id: 1,
    difficulty: "Easy",
    gridSize: { cols: 10, rows: 12 },
    lines: [
      {
        id: "line-1",
        direction: "RIGHT",
        path: [
          { x: 1, y: 3 },
          { x: 5, y: 3 },
          { x: 5, y: 5 }
        ]
      },
      {
        id: "line-2",
        direction: "UP",
        path: [
          { x: 3, y: 8 },
          { x: 3, y: 2 }
        ]
      }
    ]
  }
];