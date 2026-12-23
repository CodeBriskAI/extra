# Design notes

## Look
- Palettes from my-web-design-style `palettes.md`, applied as `:root` tokens per page:
  - Comfortable Climates (HVAC): 1. Deep Teal / Ice / Peach.
  - Billy's Auto Repair: 2. Charcoal / Bone / Barber Red.
  - Wilson's Garage: 8. Warm Cream / Olive / Terracotta (text-safe accent on olive `#F7B9A3`, 5.1:1).
  - Fleener & Roberts Automotive: 6. Stone / Ink Navy / Burgundy.
  - Honey Creek Collision & Custom Paint: 7. Deep Navy / Ivory / Antique Gold.
- Montserrat, 18px body, bold sentence-case headings with a lighter accent second line.
- Real footage or photography only, graded with the brand dark color; a gradient only behind hero text.
- Cards: 2px accent border plus a long soft shadow.

## Motion
- Hero headline rises line by line on load; section headings rise when they enter.
- Scroll-tied entrances: text travels in from the left, media from the right, landing as the section arrives.
- Rolling numbered index on the services list, magnetic CTAs, hero pointer and scroll parallax, film grain.
- Booking form slides out while the confirmation slides in (no fades).
- `prefers-reduced-motion` switches all motion off. At 900px and below: burger menu with full-screen overlay
  and static layouts.

## Contrast (computed, WCAG)
Teal/Ice 11.1, peach on teal 5.7, deep peach on ice 4.7; bone/charcoal 13.7, red on bone 5.3, bright red on charcoal 4.9;
olive/cream 7.1, white on terracotta button 5.4; navy/stone 12.5, burgundy/stone 8.0, rose on navy 5.6;
ivory/navy 12.3, gold on navy 5.7, text-safe gold on ivory 5.4.

## Media (Pexels, hotlinked for review; download and compress before launch)
- Comfortable Climates hero video: pexels.com/video/outdoor-air-conditioning-unit-in-operation-41269610 (Erik Mclean). Photo 5463575.
- Billy's hero photo 7006667, feature photo 7018497.
- Wilson's hero photo 8470679, feature photo 8478239.
- Fleener & Roberts hero photo 12185933, feature photo 8986130.
- Honey Creek hero video: pexels.com/video/man-painting-the-car-8470698 (Anastasia Shuraeva). Photo 14615263.
Photo pages are at pexels.com/photo/<id>/.

## Open items
- Rizwan's phone and email for the closing section.
- Reference sites for a second pass, if wanted.
