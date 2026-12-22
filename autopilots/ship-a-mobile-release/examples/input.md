# Example input (made up)

- project_path: `examples/project/` (a tiny invented plant-care app, "Seedling Log"; only the date logic and its test are included)
- release_goal: "version 1.4, to testers first"
- since: v1.3.0
- screen_captures: none from a real app; the example uses flat-colour placeholders
- platforms: both

Merged since v1.3.0 (output of `git log --oneline v1.3.0..HEAD` in the throwaway repo used for this example):

```
740fd7f Tidy lint config
1ca9304 Add CSV export of the watering log (#23)
4bcfc8c Fix watering date across month end (#22)
9807953 Add dark mode to the plant list (#21)
```
