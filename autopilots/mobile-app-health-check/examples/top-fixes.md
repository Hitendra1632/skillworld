# Top fixes

1. C1, src/distance.js:3. Wrong total, the thing you noticed. Small. Test: two walks add to 5.
2. C2, src/WalkList.tsx:12. One tap loses data. Small. Test: on a device.
3. U3, src/WalkList.tsx:13. Screen reader users cannot tell what the button does. Small.
4. U2, src/WalkList.tsx:11. People with large text cannot read names. Small.
5. S1, src/WalkList.tsx:8. Long lists will be slow. Medium.

Chosen in this example: fix 1 only.
