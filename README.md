# Anime Storyboard Templates

![Scene 08 character studies](cover.jpg)

## Try a six-second sequence

Open [patterns.csv](patterns.csv) and choose Arrival. Hold an empty gate for two seconds, cut to a shoe for one second, then tilt up to reveal the destination for three. At 24 fps the cuts land at frames 48 and 72. End at 144, exclusive.

For a longer exercise, open [the timing guide](LBR-timing.md). The first six rows of templates.csv form a 25-second scene. Check that the courier keeps the card in the same hand and exits screen right.

[Download the offline kit](https://github.com/CimoraStudio-Team/anime-storyboard-templates/archive/refs/heads/main.zip). Extract the ZIP first. Open index.html for layout or review.html for scoring. Keep your original images when you close the tab.

中文 · 50 套三镜结构见 patterns.csv。templates.csv 另含 18 个完整示例镜头。解压后可离线使用两个 HTML 工具。

[Character Check / 角色对照](https://cimorastudio-team.github.io/anime-storyboard-templates/review.html) — Compare two images manually, score six traits, record pose separately and export a CSV.

[Open Comic Panel Maker](https://cimorastudio-team.github.io/anime-storyboard-templates/) · [离线版 / Offline HTML](index.html)

Add up to six PNG, JPEG or WebP images. Choose a layout, drag to crop, then export a 1600 × 2000 PNG. Images stay in your browser. 中文界面请点击右上角「中文」。

[Check blocking before approving a shot](https://github.com/CimoraStudio-Team/character-consistency-benchmark/blob/main/REPORT.md) · [Plan a storyboard](https://www.cimorastudio.com/?utm_source=github&utm_medium=referral&utm_campaign=anime-storyboard-templates) · [中文摘要](https://github.com/CimoraStudio-Team/character-consistency-benchmark/blob/main/REPORT.md#中文摘要)

## Build a 24 fps timeline · 中文说明

Download [boards.py](boards.py) and [templates.csv](templates.csv) into one folder. With uv installed, run this in that folder.

```sh
uv run --python 3.12 --with opentimelineio==0.18.1 boards.py templates.csv demo.otio
```

Compare with [the example timeline](example.otio). Expect 18 shots, 1,536 frames and 64 seconds. Scene boundaries fall at 25 and 44 seconds. The script reads the result back to check shot order and durations. Choose a new filename for each run.

For your own UTF-8 CSV, supply unique shot_id values and positive whole seconds in duration_s. Rows play in file order. Extra columns become clip metadata. The timeline contains offline placeholders. Relink your own media by shot ID in an OTIO-compatible editor.

将脚本和表格放在同一目录，安装 uv 后运行上方命令。示例共 18 镜、64 秒。只做第一场时保留表头和前六行，输出文件另取新名，应得到 600 帧。自定义表格用 UTF-8，镜头编号唯一，时长为正整数秒。时间线只含剪辑点和备注，需按编号关联自己的素材。

Reusable, original storyboard templates for anime shorts and comic-to-video planning. The examples are fictional and contain no third-party characters or assets.

## Included formats

- [templates.csv](templates.csv) for spreadsheets
- [templates.json](templates.json) for scripts and tooling
- [templates.md](templates.md) for human editing

## Three complete scenes

Filter the linked files by ID prefix. Read the action from its starting pose through its last verb. Cut on the listed sound cue. Keep the camera on the same side of the action line.

- LBR · Lanterns Before Rain · 25 s · A ruined map becomes a direction.
- KTE · Loose Line · 19 s · A rooftop kite pilot must let go to save a snagged kite. Match the torn tip across the release.
- CUP · Two Cups · 20 s · A potter recognizes a visitor by the fish mark they share. Hold the silence until the second cup moves.

## Original example

**Title:** Lanterns Before Rain

**Logline:** A courier reaches a station just as the first rain erases the route marks, then chooses to guide a stranger home.

Keep east screen-right. The courier knows the road by heart. Hold on the last fold until its tip lines up with the exit, then cut on the first step.

| shot_id | duration_s | scene_goal | framing | subject_action | camera_motion | lens_or_scale | dialogue_or_audio | lighting | continuity_checks | status |
|---|---|---|---|---|---|---|---|---|---|---|
| LBR-01 | 3 | Establish isolation | wide | Empty platform and lantern | slow push | wide | Rain begins | cool dusk plus warm lantern | red scarf on bench | example |
| LBR-02 | 4 | Reveal problem | medium | Courier checks route card | micro handheld | normal | Paper and breath | cool dusk | left hand holds card | example |
| LBR-03 | 3 | Show route lost | close-up | Ink runs across mark | rack focus | macro | Ink drop | lantern edge in frame | same blue ink | example |
| LBR-04 | 5 | Introduce choice | two-shot | Stranger asks east road | lateral track | normal | Dialogue under rain | lantern between faces | faces remain screen-left/right | example |
| LBR-05 | 5 | Make solution | over-shoulder | Fold card into arrow pointing east | arc around hands | normal | Paper fold | warm bounce | red scarf visible | example |
| LBR-06 | 5 | Resolve movement | wide | Courier leads stranger east to screen right | pull back | wide | Footsteps | mixed dusk and lantern | courier camera-left | example |

## 中文指南

《雨前灯》共 6 镜、25 秒。复制 Markdown 空表，先填每镜的叙事目的，再填动作、时长和连续性。向东始终对应画面右侧，折纸箭头与出口对齐后切到迈步。

中文扩展：按 KTE 查看《松线》，按 CUP 查看《两只杯子》。下表每行是一套三镜模板，替换主体和道具即可试排。

## 50 three-shot templates

Start with 2 seconds for setup, 1 for the turn and 3 for the result. Copy three blank rows from [the worksheet](templates.md) and assign a shot to each beat. Preserve screen direction across cuts.

| Pattern | Setup | Turn | Result |
|---|---|---|---|
| Arrival | hold empty gate | shoe enters low | rise to destination |
| Departure | frame pair | hands separate | hold vacated chair |
| Pursuit | runner exits right | match on chasing feet | reveal closing gap |
| Near miss | paths converge overhead | brake locks | hold narrow clearance |
| Hidden observer | track subject | shift behind curtain | reveal watching eye |
| Delayed reveal | show reaction | trace gaze | clear foreground obstacle |
| Scale | isolate tiny figure | pull through arch | reveal giant interior |
| Deadline | show moving shadow | cut to unfinished task | shadow hits mark |
| Recognition | show unique mark | match on duplicate | return to face |
| Deception | hold confident smile | drop below table | show shaking hand |
| Refusal | offer object | reverse on closed fist | return object untouched |
| Forgiveness | frame divide | slide peace offering | share one frame |
| Bad news | follow envelope | stop on torn seal | let shoulders drop |
| Decision | show fork | cut to pivoting heel | follow chosen road |
| Reversal | show strain | release grip | track unexpected rise |
| Failure | establish target | follow throw | hold empty hoop |
| Second try | repeat failed angle | isolate changed grip | land on target |
| Transformation | capture silhouette | wipe with passing train | repeat changed outline |
| Time jump | frame small seedling | match falling rain | return to full tree |
| Memory | push to worn toy | match on fresh paint | pull to childhood room |
| Wake up | blur bright window | cut on blink | resolve ceiling fan |
| Lost object | pat empty pocket | scan floor | catch glint in drain |
| Rescue | map distance | follow reaching arm | hold joined hands |
| Trap | show bait | track approaching boot | snap to closing gate |
| Distraction | establish guard | pan to falling jar | return to open door |
| Power loss | follow flicker | hold darkness | reveal emergency glow |
| Quiet joke | frame proud pose | tilt to untied lace | hold awkward recovery |
| Parallel work | follow hammer down | match cut to stamp | show shared result |
| Handoff | track parcel right | hide behind pillar | emerge in new hands |
| Loop | center spinning coin | cut to watching crowd | return at same rotation |
| Standoff | place rivals at frame edges | cut to a twitching thumb | hold the empty center |
| False alarm | track a moving shadow | whip to a raised broom | reveal a kitten |
| Sound bridge | hold a rattling window | carry rattle over black | open on a moving train |
| Interrupted confession | push toward parted lips | flash passing headlights | return to a closed mouth |
| Invisible force | lock on still grass | trace a trough through blades | lift an abandoned scarf |
| Crowd isolation | float over packed stalls | find a still face | blur passing bodies |
| Shifting power | look down on the seated guest | rise as guest stands | look up from host height |
| Secret route | frame a dead end | press a chipped brick | slide through the opening |
| Countdown | show three lit fuses | cut down to one spark | hold on a wet wick |
| Changed allegiance | show matching badges | follow a hand removing one | reframe beside rival |
| Aftershock | center a cracked bowl | track rippling tea | hold on a spreading leak |
| Small victory | hold an unlit bulb | tighten the final wire | catch light in tired eyes |
| Misread farewell | frame a wave toward lens | reverse to smiling stranger | pan to friend behind |
| Split attention | focus on a speaker | rack to an escaping bird | return to an empty chair |
| Threshold | frame sunlit doorway | match feet crossing sill | let exposure reveal the room |
| Mirror clue | show a tidy desk | tilt into mirror | isolate hidden drawer |
| Disguise | follow boots into steam | match on swapped footwear | reveal discarded uniform |
| Distance call | hold phone against dark sky | match to bright receiver | widen on morning kitchen |
| Scale trick | fill frame with city lights | rack to giant fingers | reveal a tabletop model |
| Unfinished task | show half-painted sign | cut on falling brush | hold a second hand finishing it |

[Contribute](CONTRIBUTING.md) · [Terms](LICENSE.md) · [Changes](CHANGELOG.md)
