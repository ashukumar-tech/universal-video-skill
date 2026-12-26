import React from 'react';
import {
  Img,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';

export interface PhoneMockupProps {
  imageFile: string;
  width?: number;
  height?: number;
  delayFrames?: number;
  zoom?: boolean;
}

export const PhoneMockup: React.FC<PhoneMockupProps> = ({
  imageFile,
  width = 560,
  height = 1080,
  delayFrames = 0,
  zoom = true,
}) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();

  const enter = spring({
    frame: frame - delayFrames,
    fps,
    config: { damping: 200, stiffness: 160, mass: 0.9 },
  });

  const translateY = interpolate(enter, [0, 1], [80, 0]);
  const scaleEnter = interpolate(enter, [0, 1], [0.92, 1]);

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
        height,
        borderRadius: 56,
        padding: 14,
        background: 'linear-gradient(145deg, #272E3F, #111827)',
        boxShadow: '0 40px 100px rgba(0, 0, 0, 0.55)',
        border: '1.5px solid rgba(255,255,255,0.14)',
        transform: `translateY(${translateY}px) scale(${scaleEnter})`,
        opacity: interpolate(enter, [0, 1], [0, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        }),
        display: 'flex',
        flexDirection: 'column',
      }}
    >
      <div
        style={{
          position: 'relative',
          flex: 1,
          borderRadius: 44,
          overflow: 'hidden',
          backgroundColor: '#0B0F19',
        }}
      >
        <div
          style={{
            position: 'absolute',
            top: 14,
            left: '50%',
            transform: 'translateX(-50%)',
            width: 120,
            height: 28,
            borderRadius: 999,
            backgroundColor: '#090D16',
            zIndex: 2,
          }}
        />
        <Img
          src={staticFile(imageFile)}
          style={{
            width: '100%',
            height: '100%',
            objectFit: 'cover',
            transform: `scale(${innerScale})`,
          }}
        />
      </div>
    </div>
  );
};
