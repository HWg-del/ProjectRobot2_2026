# ProjectRobot2_2026

A Tiny:bit Pro car uses a K210 vision module for face recognition. The micro:bit V2 runs [MakeCode blocks](makecode/) and responds to each registered ID with a digit and a melody.

| K210 ID | Display | Melody |
| --- | --- | --- |
| 0 | 0 | Power Up |
| 1 | 1 | Jump Up |
| 2 | 2 | Jump Down |

Zero is a registered identity. A negative result does not trigger a new digit or melody. The music loop clears the display after playback.

## Programs and evidence

- [MakeCode application and HEX](makecode/) contains the presentation program and the K210 extension configuration.
- [Python files](src/) include a separate display test, a supplementary K210 result receiver and a PC integrity exercise for a cropped face image. The PC exercise does not access the K210 database.
- [LED photographs](screenshots/) show the independent 1, 2 and 3 display sequence. The face recognition demonstration uses IDs 0, 1 and 2.
- [Product backlog](docs/product_backlog.md), [sprint plan](docs/sprint_plan.md) and [burndown workbook](docs/Agile_Burndown.xlsx) describe the work and acceptance criteria.

## Git workflow

The product owner maintains `product-owner`, the Scrum master maintains `scrum-master` and the implementation belongs on `developer`. Merge completed changes into `main` and retain all three branches. Use the [commit history](https://github.com/HWg-del/ProjectRobot2_2026/commits/main/) to review integration.
