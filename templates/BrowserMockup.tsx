import React from 'react';
import {
  Img,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';

export interface BrowserMockupProps {
  imageFile: string;
  urlLabel?: string;
  width?: number;
  delayFrames?: number;
  zoom?: boolean;
}

export const BrowserMockup: React.FC<BrowserMockupProps> = ({
  imageFile,
  urlLabel = 'github.com/ashukumar-tech/universal-video-skill',
  width = 920,
  delayFrames = 0,
  zoom = true,
}) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();

  const enter = spring({
    frame: frame - delayFrames,
    fps,
    config: { damping: 24, stiffness: 120, mass: 1.0 },
  });

  const translateY = interpolate(enter, [0, 1], [60, 0]);
  const scaleEnter = interpolate(enter, [0, 1], [0.94, 1]);

  const innerScale = zoom
    ? interpolate(frame, [delayFrames, durationInFrames], [1, 1.04], {
        extrapolateLeft: 'clamp',
        extrapolateRight: 'clamp',
      })
    : 1;

  return (
    <div
      style={{
        width,
        borderRadius: 24,
        overflow: 'hidden',
        backgroundColor: '#111827',
        border: '1.5px solid rgba(255,255,255,0.12)',
        boxShadow: '0 36px 90px rgba(0, 0, 0, 0.5)',
        transform: `translateY(${translateY}px) scale(${scaleEnter})`,
        opacity: interpolate(enter, [0, 1], [0, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        }),
        fontFamily: 'Inter, system-ui, -apple-system, sans-serif',
      }}
    >
      {/* Top chrome bar */}
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          gap: 10,
          padding: '16px 22px',
          backgroundColor: '#182032',
          borderBottom: '1px solid rgba(255,255,255,0.08)',
        }}
      >
        <div style={{ width: 14, height: 14, borderRadius: 999, backgroundColor: '#EF4444' }} />
        <div style={{ width: 14, height: 14, borderRadius: 999, backgroundColor: '#F59E0B' }} />
        <div style={{ width: 14, height: 14, borderRadius: 999, backgroundColor: '#22C55E' }} />
        <div
          style={{
            marginLeft: 16,
            padding: '6px 16px',
            borderRadius: 999,
            backgroundColor: 'rgba(255,255,255,0.06)',
            color: '#9CA3AF',
            fontSize: 20,
            overflow: 'hidden',
            whiteSpace: 'nowrap',
            textOverflow: 'ellipsis',
            flex: 1,
          }}
        >
          {urlLabel}
        </div>
      </div>

      {/* Viewport */}
      <div style={{ width: '100%', overflow: 'hidden', backgroundColor: '#0B0F19' }}>
        <Img
          src={staticFile(imageFile)}
          style={{
            width: '100%',
            display: 'block',
            objectFit: 'cover',
            transform: `scale(${innerScale})`,
          }}
        />
      </div>
    </div>
  );
};
