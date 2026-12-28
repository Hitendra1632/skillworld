# Not yet ready to go online
One Must do is open. On your own computer the app can be used now.
## Must do
- [ ] Fix 1, slow down guesses. Test: send 11 wrong passwords: `for i in 1 2 3 4 5 6 7 8 9 10 11; do curl -s -o /dev/null -w '%{http_code} ' -u salon:wrong http://127.0.0.1:8000/; done`. Before: eleven times 401. After: ten times 401, then 429.
## Done and tested
- [x] Password on every page: 200 before, 401 after
- [x] Forms only from the app's own page: 303 before, 403 after
- [x] Size limit: 400 before, 413 after
## Should do
- [ ] Fix 2, delete old appointments. How long to keep them: [to confirm]
- [ ] Fix 3, private database file
## When you choose a host
- [ ] [ADD: host] uses https, so the password cannot be read on the way
- [ ] Backups: who can read them [to confirm]
Next action: put in Fix 1 before giving anyone a web address.
Folder: <your folder>/run-a-software-startup/pre-launch-security-check-2
