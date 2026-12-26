import React from 'react';
import { interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';

export interface KineticTitleProps {
  badge?: string;
  headline: string;
  subtitle?: string;
  accentColor?: string;
  textColor?: string;
  mutedColor?: string;
  align?: 'center' | 'left';
  delayFrames?: number;
}

export const KineticTitle: React.FC<KineticTitleProps> = ({
  badge,
  headline,
  subtitle,
  accentColor = '#818CF8',
  textColor = '#F9FAFB',
  mutedColor = '#9CA3AF',
  align = 'center',
  delayFrames = 0,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const badgeSpring = spring({
    frame: frame - delayFrames,
    fps,
    config: { damping: 14, stiffness: 200, mass: 0.7 },
  });

  const headlineSpring = spring({
    frame: frame - (delayFrames + 6),
    fps,
    config: { damping: 200, stiffness: 180, mass: 0.8 },
  });

  const subtitleOpacity = interpolate(
    frame,
    [delayFrames + 12, delayFrames + 26],
    [0, 1],
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  const subtitleY = interpolate(
    frame,
    [delayFrames + 12, delayFrames + 26],
    [20, 0],
    { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }
  );

  return (
    <div
      style={{
        display: 'flex',
        flexDirection: 'column',
        alignItems: align === 'center' ? 'center' : 'flex-start',
        textAlign: align,
        gap: 24,
        fontFamily: 'Inter, system-ui, -apple-system, sans-serif',
      }}
    >
      {badge && (
        <div
          style={{
            padding: '10px 24px',
            borderRadius: 999,
            backgroundColor: `${accentColor}22`,
            border: `1.5px solid ${accentColor}66`,
            color: accentColor,
            fontSize: 28,
            fontWeight: 700,
            letterSpacing: 1.2,
            textTransform: 'uppercase',
            transform: `scale(${badgeSpring})`,
            opacity: interpolate(badgeSpring, [0, 1], [0, 1], {
              extrapolateLeft: 'clamp',
              extrapolateRight: 'clamp',
            }),
          }}
        >
          {badge}
        </div>
      )}

      <h1
        style={{
          margin: 0,
          fontSize: 82,
          fontWeight: 800,
          lineHeight: 1.06,
          letterSpacing: -1.5,
          color: textColor,
          transform: `translateY(${interpolate(headlineSpring, [0, 1], [36, 0])}px)`,
          opacity: interpolate(headlineSpring, [0, 1], [0, 1], {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
          }),
        }}
      >
        {headline}
      </h1>

      {subtitle && (
        <p
          style={{
            margin: 0,
            maxWidth: 820,
            fontSize: 38,
            fontWeight: 500,
            lineHeight: 1.28,
            color: mutedColor,
            opacity: subtitleOpacity,
            transform: `translateY(${subtitleY}px)`,
          }}
        >
          {subtitle}
        </p>
      )}
    </div>
  );
};
