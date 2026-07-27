import React, { useState } from 'react';
import { LEVELS } from './data/levels';
import GameCanvas from './components/GameCanvas';

export default function App() {
  const [currentLevelIndex, setCurrentLevelIndex] = useState(0);
  const currentLevel = LEVELS[currentLevelIndex];

  const handleClearLevel = () => {
    if (currentLevelIndex < LEVELS.length - 1) {
      setCurrentLevelIndex(prev => prev + 1);
    } else {
      alert("🎉 Level Cleared!");
    }
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', minHeight: '100vh', backgroundColor: '#f5f5f7', fontFamily: 'sans-serif' }}>
      <h1>Level {currentLevel.id}</h1>
      <GameCanvas
        levelData={currentLevel}
        onClearLevel={handleClearLevel}
      />
    </div>
  );
}


