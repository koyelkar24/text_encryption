import React, { useRef, useEffect, useState } from 'react';
import { pointToSegmentDistance } from '../utils/collision';

const CELL_SIZE = 35;

export default function GameCanvas({ levelData, onClearLevel }) {
  const canvasRef = useRef(null);
  const [lines, setLines] = useState([]);

  useEffect(() => {
    setLines(JSON.parse(JSON.stringify(levelData.lines)));
  }, [levelData]);

  const handleCanvasClick = (e) => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const rect = canvas.getBoundingClientRect();
    const clickX = e.clientX - rect.left;
    const clickY = e.clientY - rect.top;

    lines.forEach((line) => {
      if (line.isMoving || line.isCleared) return;

      for (let i = 0; i < line.path.length - 1; i++) {
        const p1 = line.path[i];
        const p2 = line.path[i + 1];
        const dist = pointToSegmentDistance(
          clickX, clickY,
          p1.x * CELL_SIZE, p1.y * CELL_SIZE,
          p2.x * CELL_SIZE, p2.y * CELL_SIZE
        );

        if (dist < 15) {
          triggerLineMove(line.id);
          break;
        }
      }
    });
  };

  const triggerLineMove = (lineId) => {
    setLines(prev => prev.map(l => l.id === lineId ? { ...l, isMoving: true, offset: 0 } : l));
  };

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    let animationFrameId;

    const render = () => {
      ctx.clearRect(0, 0, canvas.width, canvas.height);

      // Draw Grid Dots
      ctx.fillStyle = '#bbb';
      for (let x = CELL_SIZE; x < canvas.width; x += CELL_SIZE) {
        for (let y = CELL_SIZE; y < canvas.height; y += CELL_SIZE) {
          ctx.beginPath();
          ctx.arc(x, y, 2.5, 0, Math.PI * 2);
          ctx.fill();
        }
      }

      // Render Lines
      lines.forEach((line) => {
        if (line.isCleared) return;

        ctx.strokeStyle = '#111';
        ctx.lineWidth = 5;
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';

        ctx.beginPath();
        line.path.forEach((pt, idx) => {
          let px = pt.x * CELL_SIZE;
          let py = pt.y * CELL_SIZE;

          if (line.isMoving) {
            if (line.direction === 'RIGHT') px += line.offset;
            if (line.direction === 'LEFT') px -= line.offset;
            if (line.direction === 'UP') py -= line.offset;
            if (line.direction === 'DOWN') py += line.offset;
          }

          if (idx === 0) ctx.moveTo(px, py);
          else ctx.lineTo(px, py);
        });
        ctx.stroke();

        // Animate line movement off screen
        if (line.isMoving) {
          line.offset += 8;
          if (line.offset > 600) {
            line.isMoving = false;
            line.isCleared = true;
          }
        }
      });

      // Win Condition Check
      if (lines.length > 0 && lines.every(l => l.isCleared)) {
        onClearLevel();
      }

      animationFrameId = requestAnimationFrame(render);
    };

    render();
    return () => cancelAnimationFrame(animationFrameId);
  }, [lines]);

  return (
    <canvas
      ref={canvasRef}
      width={levelData.gridSize.cols * CELL_SIZE}
      height={levelData.gridSize.rows * CELL_SIZE}
      onClick={handleCanvasClick}
      style={{ background: '#ffffff', borderRadius: '12px', boxShadow: '0 4px 20px rgba(0,0,0,0.1)', cursor: 'pointer' }}
    />
  );
}