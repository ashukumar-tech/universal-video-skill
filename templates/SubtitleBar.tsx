import React from 'react';
import { interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';

export interface SubtitleBarProps {
  text: string;
  highlightWord?: string;
  accentColor?: string;
  textColor?: string;
  bottomOffset?: number;
  delayFrames?: number;
}

export const SubtitleBar: React.FC<SubtitleBarProps> = ({
  text,
  highlightWord,
  accentColor = '#EF4444',
  textColor = '#F9FAFB',
  bottomOffset = 340,
  delayFrames = 0,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const enter = spring({
    frame: frame - delayFrames,
    fps,
    config: { damping: 18, stiffness: 190, mass: 0.7 },
  });

  const words = text.split(' ');
  const normalizedHighlight = highlightWord?.toLowerCase().replace(/[^a-z0-9]/g, '');

  return (
    <div
      style={{
        position: 'absolute',
        left: 64,
        right: 64,
        bottom: bottomOffset,
        display: 'flex',
        justifyContent: 'center',
        pointerEvents: 'none',
        fontFamily: 'Inter, system-ui, -apple-system, sans-serif',
      }}
    >
      <div
        style={{
          padding: '16px 30px',
          borderRadius: 22,
          backgroundColor: 'rgba(10, 10, 14, 0.78)',
          border: '1px solid rgba(255, 255, 255, 0.12)',
          boxShadow: '0 16px 40px rgba(0, 0, 0, 0.45)',
          display: 'flex',
          flexWrap: 'wrap',
          justifyContent: 'center',
          gap: '8px 12px',
          transform: `translateY(${interpolate(enter, [0, 1], [18, 0])}px) scale(${interpolate(enter, [0, 1], [0.95, 1])})`,
          opacity: interpolate(enter, [0, 1], [0, 1], {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
          }),
        }}
      >
        {words.map((word, index) => {
          const cleanWord = word.toLowerCase().replace(/[^a-z0-9]/g, '');
          const isHighlighted =
            Boolean(normalizedHighlight) && cleanWord === normalizedHighlight;

          return (
            <span
              key={`${word}-${index}`}
              style={{
                fontSize: 38,
                fontWeight: isHighlighted ? 800 : 600,
                lineHeight: 1.2,
                color: isHighlighted ? '#FFFFFF' : textColor,
                backgroundColor: isHighlighted ? accentColor : 'transparent',
                padding: isHighlighted ? '2px 12px' : '2px 0px',
                borderRadius: isHighlighted ? 10 : 0,
              }}
            >
              {word}
            </span>
          );
        })}
      </div>
    </div>
  );
};
