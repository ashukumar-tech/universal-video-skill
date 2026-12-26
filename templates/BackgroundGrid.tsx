import React from 'react';
import { AbsoluteFill, interpolate, useCurrentFrame } from 'remotion';

export interface BackgroundGridProps {
  backgroundColor?: string;
  glowColor?: string;
  gridColor?: string;
  gridSize?: number;
  animateGlow?: boolean;
  children?: React.ReactNode;
}

export const BackgroundGrid: React.FC<BackgroundGridProps> = ({
  backgroundColor = '#050507',
  glowColor = 'rgba(239, 68, 68, 0.22)',
  gridColor = 'rgba(255, 255, 255, 0.045)',
  gridSize = 72,
  animateGlow = true,
  children,
}) => {
  const frame = useCurrentFrame();

  const glowScale = animateGlow
    ? interpolate(Math.sin(frame / 28), [-1, 1], [0.95, 1.08])
    : 1;

  const gridOffsetY = (frame * 0.4) % gridSize;

  return (
    <AbsoluteFill
      style={{
        backgroundColor,
        overflow: 'hidden',
      }}
    >
      {/* Subtle drifting grid */}
      <AbsoluteFill
        style={{
          backgroundImage: `
            linear-gradient(to right, ${gridColor} 1px, transparent 1px),
            linear-gradient(to bottom, ${gridColor} 1px, transparent 1px)
          `,
          backgroundSize: `${gridSize}px ${gridSize}px`,
          backgroundPosition: `0px ${gridOffsetY}px`,
        }}
      />

      {/* Ambient radial glow */}
      <AbsoluteFill
        style={{
          background: `radial-gradient(circle at 50% 38%, ${glowColor} 0%, transparent 58%)`,
          transform: `scale(${glowScale})`,
          pointerEvents: 'none',
        }}
      />

      {/* Soft edge vignette */}
      <AbsoluteFill
        style={{
          background:
            'radial-gradient(circle at 50% 50%, transparent 52%, rgba(0, 0, 0, 0.65) 100%)',
          pointerEvents: 'none',
        }}
      />

      {children}
    </AbsoluteFill>
  );
};
