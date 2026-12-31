# Finishing checklist (3D reel)

Target: templates/3d-reel. Check every item on real rendered frames.

## Look
- 3 lights: warm key with soft shadows, blue rim, orange rim; RoomEnvironment at about 0.4.
- Rounded edges on every solid (RoundedBoxGeometry). No sharp default cubes.
- Materials differ: gold (metal .9, rough .22), velvet (rough .75), glossy plastic (rough .3).
- Depth of field, gentle bloom (strength .28, threshold 1.0), vignette, grain.
- A real set behind the action (wall or curtain, floor, small lamps), never a plain colour.

## Motion
- Every object enters: drop with squash, spring scale, spin or slide.
- Camera moves in every scene, with a short whip and flash on scene change.
- Something new happens at least every 1.5 s. The action matches the spoken words.

## Text
- Small white chip, big yellow word, small white chip; Anton; top 90-480 px.
- Scene label chip at the bottom. Nothing below 1850 px.

## Reject and fix
Washed-out glow, grey milky floor, text covering objects, objects cut at the sides,
flat slideshow, the same set as the previous reel.

## Cinematic feel (the usual gap in weak renders)

Before writing code, make a shot table, one row per spoken line: set corner, camera move, lens (fov), light colour, hero action, particles. Show it to the user.

1. **One real place, built in detail.** A place from the topic (for exams: a photocopy shop). At least 60 props in 3 depth layers: blurred foreground, hero, background with shelves, a Hindi signboard, a rate card, small clutter. Never one repeated row of boxes.
2. **The camera travels.** No two neighbouring shots share framing. Mix extreme close-up, low angle, top-down, fly-through, pull-back reveal. The camera position changes a lot inside each shot, not a few degrees.
3. **Light tells the story.** At least 3 looks across the reel (for example daylight shop, orange burst, dark with one glowing line). Change on a beat.
4. **Objects do the verb.** "Print" shows a head moving and ink appearing. "Analyse" shows many slips flying in a spiral and sorting. "Upload" shows pages feeding into a machine. A card that only appears fails.
5. **Effects.** At least 4 per reel: particle burst, sparks, paper storm, glowing trail, speed lines, a stamp slam with shake.
6. **One original guide character** that is attached to the world, moves to each action and reacts. Never a brand logo or a look-alike.
7. **Paper and cloth bend.** Use subdivided planes with curved vertices, not flat boxes.
8. **Captions** change every 0.5-1 s, 2-4 words, the key word much bigger, never over the hero.

Gate: render 3 frames per scene (start, middle, end). If the frames of one scene look almost the same, or two scenes share a framing, redo them.
