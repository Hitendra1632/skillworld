# React Native findings

- S1 (medium) src/WalkList.tsx:8 : a ScrollView renders every walk at once; a FlatList only renders what is near the screen.
- S2 (low) src/WalkList.tsx:10 : inline style objects are recreated on every render.
