Stack: React Native (from package.json)

# Code findings

- C1 (high) src/distance.js:3 : the loop started at index 1, so the first walk was left out of the total. Confirm with a two-walk test. (Line as it was before the fix.)
- C2 (medium) src/WalkList.tsx:12 : delete runs on one tap with no confirmation or undo. Confirm by tapping it on a device.
