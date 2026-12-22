# Fix report

## Fix 1 (C1)
Changed `src/distance.js` (loop starts at 0) and added one test in `test/distance.test.js`. Both belong to fix 1.
The new test failed before the change and passes after it.
Not committed or pushed. Fixes 2 to 5 were not applied. Nothing was tried on a device.

## Tests before
```
✔ empty list is zero (0.365709ms)
ℹ tests 1
ℹ suites 0
ℹ pass 1
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 55.922917
```

## Tests after
```
✔ empty list is zero (0.376292ms)
✔ counts the first walk (0.067542ms)
ℹ tests 2
ℹ suites 0
ℹ pass 2
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 55.453542
```
