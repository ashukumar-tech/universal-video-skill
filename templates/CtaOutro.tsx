import React from 'react';
import {
  Img,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';

export interface CtaOutroProps {
  logoFile?: string;
  keyword: string;
  title?: string;
  subtitle?: string;
  accentColor?: string;
  textColor?: string;
  mutedColor?: string;
  logoBackground?: string;
}

export const CtaOutro: React.FC<CtaOutroProps> = ({
  logoFile,
  keyword,
  title = 'Want the GitHub Link?',
  subtitle = 'I will DM it to you automatically',
  accentColor = '#818CF8',
  textColor = '#F9FAFB',
  mutedColor = '#9CA3AF',
  logoBackground,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const logoScale = spring({
    frame,
    fps,
    config: { damping: 14, stiffness: 180, mass: 0.7 },
  });

  const textEnter = spring({
    frame: frame - 8,
    fps,
    config: { damping: 200, stiffness: 170, mass: 0.8 },
  });

  const pillScale = spring({
    frame: frame - 16,
    fps,
    config: { damping: 12, stiffness: 200, mass: 0.65 },
  });

  return (
    <div
      style={{
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        textAlign: 'center',
        gap: 32,
        padding: '0 64px',
        fontFamily: 'Inter, system-ui, -apple-system, sans-serif',
      }}
    >
      {logoFile && (
        <div
          style={{
            padding: logoBackground ? 18 : 0,
            borderRadius: 28,
            backgroundColor: logoBackground ?? 'transparent',
            transform: `scale(${logoScale})`,
            opacity: interpolate(logoScale, [0, 1], [0, 1], {
              extrapolateLeft: 'clamp',
              extrapolateRight: 'clamp',
            }),
          }}
        >
          <Img
            src={staticFile(logoFile)}
            style={{ width: 124, height: 124, objectFit: 'contain' }}
          />
        </div>
      )}

      <div
        style={{
          display: 'flex',
          flexDirection: 'column',
          gap: 16,
          transform: `translateY(${interpolate(textEnter, [0, 1], [30, 0])}px)`,
          opacity: interpolate(textEnter, [0, 1], [0, 1], {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
          }),
        }}
      >
        <h2
          style={{
            margin: 0,
            fontSize: 66,
            fontWeight: 800,
            color: textColor,
            lineHeight: 1.1,
          }}
        >
          {title}
        </h2>
        <p
          style={{
            margin: 0,
            fontSize: 36,
            fontWeight: 500,
            color: mutedColor,
          }}
        >
          {subtitle}
        </p>
      </div>

      <div
        style={{
          display: 'inline-flex',
          alignItems: 'center',
          gap: 16,
          padding: '22px 44px',
          borderRadius: 999,
          backgroundColor: accentColor,
          color: '#FFFFFF',
          fontSize: 42,
          fontWeight: 800,
          letterSpacing: 1,
          boxShadow: `0 20px 60px ${accentColor}55`,
          transform: `scale(${pillScale})`,
          opacity: interpolate(pillScale, [0, 1], [0, 1], {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
          }),
        }}
      >
        <span>Comment</span>
        <span
          style={{
            padding: '4px 18px',
            borderRadius: 14,
            backgroundColor: 'rgba(255,255,255,0.2)',
          }}
        >
          {keyword}
        </span>
      </div>
    </div>
  );
};
