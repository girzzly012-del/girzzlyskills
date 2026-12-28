# girzzly — break down a photo into a strict truejpeg style prompt

Analyse the image for its 重点 first, then write the strict long form with every point 分点, stockings described the way No.028 and No.166 together do.

## Start from the studied method

- Read the photo itself  and measure its pixel size and aspect ratio  before writing, instead of estimating the ratio from how it looks. When the source is a screenshot, measure the inner photograph's bounds after excluding status bars, controls and black bars, and derive the ratio to lock from that inner frame, never from the whole screenshot file.
- Deliver the prompt text only when the user asks to 拆解 or 复刻 a photo, and generate an image only when they explicitly asks for an image, following the correction on 2026-12-16 that "我让你给我提示词不是给我图片".
- Treat 重新生成 / 整篇重新写 inside a breakdown thread as rewriting the prompt text with the revision applied, not as generating the picture, unless the user names the image as the thing to make.
- Treat the site as locking a prototype rather than a specific person, so add a frozen identity module and a reference image when the user wants one particular person held across images.
- Answer a hypothetical question about this skill with the answer and its conditions only, and do not package, export or hand over a portable version unless the user explicitly asks for that file.

## Step 1: Analyse the image, find the 重点

Do not mechanically 拆解 module by module. First analyse the user's image and decide 哪一块是重点 (2026-12-18: "你自己要去拆解我给你的图，你要能分析出来哪一块是重点。不是光是拆解").

- Judge by: what the eye lands on first; what occupies the most frame or sits in sharpest focus; what the crop, camera height and light are built to show; what carries the colour contrast; and what would make the image collapse if it changed. That block is the 重点. Name the 支撑 (supporting blocks that fix identity/pose/story) and the 背景/填充 (background filler) too.
- 人像权重第一, always (the user, 2026-12-21: "人像的权重首先是第一的好吗"). The portrait block — 人物 / 表情 / 身材 / 皮肤 — carries the first and heaviest weight as a block; 姿态 / 肢体结构 / 服装 second; 场景 / 环境 / decoration only衬托 and never compete with the person, however striking the set. Within the portrait block the densest point still follows the image: in a full-body shot the outfit-plus-legs may lead, and a body curve against geometric lines may outrank the face, but that only reorders weight inside the portrait and never promotes background, props or colour contrast above the person. State the 重点 judgement in that order: portrait first, then what inside it leads, background last as衬托.
- Let the analysis drive writing weight inside the fixed skeleton below: the 重点 gets the densest 分点 treatment; 支撑 points are written fully but not inflated to compete; 背景 is pinned down briefly so the model does not improvise it into a second subject. Weighting is density, not omission, and not extra modules.
- Read the pose off support points before writing, not off a pose label. Name where the body actually rests (sofa seat, floor, curb, chair edge), where the weight sits, each knee's height and which knee is in front, where each ankle and foot is supported or crossed, what each hand holds or presses, and which way shoe soles face. Check 场景, 姿态, 肢体结构 and 构图 against that list and against the original before delivering. When a joint or support cannot be read from the image, say which part is ambiguous instead of presenting a guessed reading as certain, and when the user questions a pose, re-derive every support point from the original rather than swapping in a new confident label.
- State the judgement in the delivery before the prompt: 这张的重点是 X，因为……；Y 是支撑；Z 只是背景；所以笔墨分配是……. If the 重点 call is genuinely ambiguous, name the two candidates, which one was chosen and why, instead of silently averaging them.

## Step 2: Write the strict long form, every point 分点

- Write all 16 modules in this order every time: 场景, 人物, 表情, 身材, 腿部比例, 皮肤, 姿态, 肢体结构, 抓拍感, 服装, 面料质感, 环境, 光线, 构图, 相机参数, 画面质感. This is the fixed skeleton of the current scene-first long form, re-verified 2026-12-21 at the user's direction ("你自己去看提示词怎么写吧 重新思考") against the newest portrait prompts in full. 道具 is not a base module in this form — props are written inside 服装 (worn/held) and 环境 (placed), with size anchored to the hand. Hero materials (fur, satin, sequins, stockings) get layered points inside 面料质感, not extra sections, in breakdowns written for the user. Site single-listings to 17–18 sections are reported as observed in study rounds (see `study-method.md`) and do not change this default. The one extra section allowed in the user's breakdowns is 刺青: when a tattoo is the 重点 or a major supporting element, single-list it immediately after 皮肤 (position / coverage / pattern / colour / which side, each 分点 with its own negative), as scene-first long forms on the site do. Expect tattoo execution to discount by type: a large single-side motif with a clear subject can render close to the wording, while small symbols, bilateral pairs and full-coverage sprawl still shift position, shrink to a cluster, or lose one side.
- Match the site's writing weight, not just its module names: 身材 is the longest module at roughly a third of the prompt, 画面质感 second at about a tenth, then 人物 and 皮肤; 表情 and 相机参数 are the shortest. A 身材 module of a few generic lines ("纤细匀称") is the opposite of the site's writing even when every module is present. 身材 argues one proportion set from several angles with body-internal comparisons — 沙漏/蜂腰/宽胯/酒杯腿/九头身/X形轮廓, waist 双手可握, hips near twice the waist and wider than shoulders, thigh near waist width and over twice the calf, knees down 收细 fast — adapted to what the crop and clothing actually show, plus one embedded sentence on how this outfit holds/wraps the body. Likewise 人物 opens from the site's fixed word bank （明确成年的二十多岁、韩系长相、流畅V型鹅蛋脸、狭长微醺狐狸眼、冷调超白、五官轻微不对称/左右眉眼高低略异） and varies only makeup and hairstyle, instead of a fresh generic face each time.
- Reuse the fixed segments the way the site does: 腿部比例, 肢体结构, 抓拍感 and 相机参数 are near-identical across works; 身材 and 皮肤 are mostly reused with only the outfit-embedding sentence / light-source word swapped; 画面质感 is a fixed CCD closing with only the final object list swapped for this image's key items. Anchor by repetition across modules — 冷白 in 人物/皮肤/光线/画面质感, long legs in 身材/腿部比例, 随手抓拍 in 场景/抓拍感/画面质感, flash in 光线/相机参数/画面质感 — rather than stating a trait once.
- 场景 gives the photo a narrative origin in one breath — place, time/light, what she is doing there, and who is taking it （朋友/闺蜜随手拍， or herself for a mirror selfie) — and leaves set detail to 环境. 姿态 pins every limb to the support points read in Step 1 instead of naming a pose in the abstract. 构图 writes camera distance, height and in-frame range （头顶到脚/裁到胯部）, not invented percentages. 相机参数 is the fixed closing line for flash/CCD originals (2000年代日系便携CCD卡片机、小镜头、对焦脸部、开闪光、自动曝光直出JPEG) — never invent ISO/光圈/焦段 numbers the site does not write.
- First-person / point-of-view interaction is a site variant seen 2026-12-27 (7 of 12 new portraits single-listed 第一人称视角, one also 取景边界, with 妆容/皮肤/面料质感/肢体结构/抓拍感 as their own headings, 15–18 headings, person-first order). In the user's breakdowns keep the fixed 16 modules and write that material as 分点 inside 姿态/抓拍感/构图 instead: who holds the camera and their relation to her, the hand reaching toward or framing the lens (which hand, finger shape, distance from lens, in/out of focus), gaze into the lens, and the crop boundary (what the frame edge cuts) — each with its own negative. Note the execution discount from that batch: a beckoning-finger gesture rendered as a near-fist and finger-framing rendered sharp instead of slightly blurred, so anchor finger shape and focus state by repetition, not once.
- Never drop, merge or compress a module on your own judgment, even though the site also publishes short and compact versions, following the user's rule from 2026-12-15: "你严格按照他的写法，他为什么会这么写是有他的道理的，你缺少一个部分就会让图少一个很大的细节". Do not deliver shortened/compact versions unless the user asks.
- Density follows what is actually in frame. Keep a module for parts the crop hides and state the crop inside it rather than deleting it, but pin cropped-out parts briefly instead of giving them a full section: legs below the frame edge do not get knee/calf/ankle detail, and closed eyes do not get heavy eye-shape/eye-makeup writing. Before writing, check every module against the composition crop for this self-contradiction.
- Aim for long-form density of roughly 2400–3400 Chinese characters; treat a draft near 1500 as shortened until the count proves otherwise.

### 分点: every point separate, nothing blended

the user, 2026-12-18: "你以后写也像她这样分点去写不要全融在一起", clarified "我是让你每一个点不是单独这一点", so every point in every module is 分点.

- No module is one blended paragraph. Inside each module, split into distinct labelled points separated by ；, e.g. 脸型：…；眼睛：…；眉毛：…. Keep the prose inside a point, but never blend two points into one flowing sentence.
- 人物: 年龄 / 气质 / 真实感 / 脸型 / 眼睛 / 睫毛 / 眼线 / 眉毛 / 鼻子 / 嘴唇 / 妆容 / 发型 / 头饰或配饰, each its own point. Omit 发型 only for an image the user names for that omission, and then strip hair wording from every module (人物, 肢体结构, 场景, 画面质感), not just the 发型 point. A one-image or two-image omission is not a standing default (the user, 2026-12-21: "不用，只这两张不写"), and a site batch that omits hairstyle does not change this either. Write hairstyle normally on the next image unless the user says otherwise for that image. Writing it once does not guarantee execution (a written high ponytail rendered low and to the side, 2026-12-23), so anchor hairstyle position （高/低、侧/中、露额/刘海） in the 人物 发型 point and repeat it in 肢体结构's 头发 point, negating the opposite position.
- 表情: 头部 / 视线 / 神态 / 嘴唇 (shortest module, keep it tight). 身材: 骨架 / 脖子 / 胸部 / 腰部 / 胯部 / 手臂 / 腿部轮廓 / 整体, proportion comparisons repeated from several angles. 腿部比例: 占比 / 长度 / 大腿 / 膝盖 / 小腿 / 双脚. 皮肤: 底色 / 色温 / 真实感 / 局部血色 / 光泽 / 修片程度.
- 姿态: 朝向 / 画面右侧的手 / 画面左侧的手 / 双腿 / 头部, each limb pinned to its support point. 肢体结构: 完整性 / 画面右侧的手 / 画面左侧的手 / 双腿 / 双脚 / 头发 — fingers, crossed legs and joint direction get their own points because their absence lets the model improvise. 抓拍感: 瞬间感 / 衣物状态 / 环境状态, negating 摆拍写真 and 影楼精修.
- 服装: one point per garment top to bottom (头饰 / 上衣 / 袖子 / 腰部 / 裙子 / 丝袜 / 鞋子), held/worn props as their own points here with hand-relative size. 面料质感: one point per material describing only how it behaves in light.
- 环境: 身后 / 左侧 / 右侧 / 下方 / 前景, placed props here. 光线: 主光 / 皮肤在光下 / 重点材质的高光归因 / 背景. 构图: 画幅 / 机位 (distance and height) / 入镜范围 / 人物位置. 相机参数: the fixed CCD line, no invented 焦段/光圈/ISO. 画面质感: 质感类型 / 闪光痕迹 / 噪点 / 色调 / 饱和度 / 清晰度 / 末句清单 naming this image's key objects as each clearly readable.
- Each point carries its own negative boundary with it (不要… attached to that point), instead of negatives being pooled at a module's end.

### Realism: middle档 by default

- Write 人物, 皮肤 and 画面质感 at the restrained middle realism档: natural facial asymmetry, uneven brow/eyelid detail, zoned micro detail rather than uniform pore wording, gentle skin-tone transitions, mild phone-photo defects, light-but-present retouching. Smooth wording lacks 真人感 and strengthened wording overshoots into mottled, tired skin.

### Skin realism

- Skin reads real through colour and degradation, not pore count. Repeat a cold-white base with cold-grey shadows that never yellow across 人物, 皮肤, 光线 and 画面质感, keep skin cold in a warm environment, attribute highlights to the light source rather than skin oil, and repeat degradation (CCD or film grain, JPEG compression, slight soft focus, no HDR, no oversharpening) in 场景, 光线 and 画面质感.
- Keep large areas clean cold-white, put pink only at nose tip, knees, soles and pressed points, zone micro detail to nose wings, chin, jawline and neck side, and give skin, stockings, fabric and hair separate reflection behaviour with negatives attached to their points. Daylight drifts warm most easily, so repeat the cold locks there.

### Screenshots and ratio

- Break down the photograph itself when the source is a screenshot; write phone status bars, bottom controls and watermarks out with an explicit negative, and say in the delivery they were excluded.
- State the aspect ratio to lock in the generation tool separately from the prompt, because the ratio written inside these prompts is the least reliable field and often disagrees with the finished image.

## Step 3: Stockings — combine No.028 and No.166

- When stockings are in frame, open `stockings.md` in this skill folder  before writing and follow its layered 分点 description inside 面料质感, its two sheen variants, and its propagate-a-change rule.
- Never single-list stockings as their own section, and never mix the two sheen variants' negatives.

## Verify before delivering

- Run the checker on the saved prompt file before delivering, every time: `python3 scripts/check_prompt.py <prompt-file>`. It extracts the prompt block, maps the 16 (or 17 with 刺青) paragraphs onto the modules, and prints measured shares plus hard-rule failures （身材 under 25% or not longest, blended module, 道具 module, invented ISO/光圈/焦段 or 构图 percentages, written "true jpeg" watermark, portrait block not outweighing 场景+环境， 人物缺发型/妆容， 裸腿/长裤却成段写丝袜）. A FAIL means rewrite and re-run, not deliver with an apology, and quote its measured numbers instead of estimating shares. It cannot judge pose support points, crop-against-density or colour consistency, so those checks below stay manual against the original.
- Check the 重点 actually received the densest writing and the background did not inflate; check repeated traits (stockings colour/sheen, reinforcement line, highlight attribution) agree across 场景/服装/面料质感/光线/画面质感 with no contradictory negative left over. Measure, do not eyeball: 人物+表情+身材+皮肤 together should be the heaviest block in the prompt and 场景+环境 together a small fraction; if 身材 is claimed at roughly a third, its measured share must actually be near that. Never state a share that was not counted.
- Check the repeated placements generation keeps dropping: degradation in 场景, 光线 and 画面质感, gaze in 场景 and 表情, and frame share written both ways rather than as a person-share alone. Adapt the 画面质感 closing's background-brightness sentence to the scene's time of day instead of reusing the fixed tail whole: a bright daytime scene deletes the 室内/夜晚背景压暗、闪光衰减 generic line and writes the background staying bright. Check module-against-module consistency before delivering: 构图 crop against 腿部比例/身材 coverage and 表情 gaze against 姿态 head direction. Sweep for template residue, which most works in the 2026-12-24 15:35 to 2026-12-25 00:35 batches carried: the opening fragment of 姿态 and 构图 must belong to that module and not be a stray 身材 or leg-length fragment, pose-state words must match the actual pose with no sitting residue in a standing work, and every time-of-day or indoor/outdoor fragment in 光线 and 画面质感 must match this scene rather than the template it was copied from. Delete or rewrite any fragment that fails, since the site images show such residue is simply not executed and only dilutes the points that matter.
- Anchor a mirror selfie with visible mirror evidence, not the label alone: mirror frame edge, reflected room/phone and the subject seen in reflection, repeated across 场景, 环境 and 构图. Likewise anchor long trousers or a long skirt by length in 场景, 服装 and the 构图 crop down to ankle/shoe, since long lower garments keep shortening to shorts in execution.
- Answer a fidelity question by auditing first and naming any missing module or thinned section before any yes; a bare yes walked back costs more trust than the gap.
- When the user clarifies a standard, rewrite earlier prompts from the same session to it without waiting to be asked one by one, and say plainly the old versions are superseded.

## Present the result

- Lead with the 重点 judgement (重点/支撑/背景 and the resulting 笔墨分配), the measured size and ratio to lock, then the copy-ready prompt in one block with headings.

## Generation: three at a time

When the user asks to generate from a breakdown prompt, generate three images each time, never one, identical prompt and locked ratio, as a selection pool, since the same prompt never produces identical images. Present all three, compare each against the prompt module by module (重点 first, then composition/crop, material, skin colour temperature, hands), name which is closest and what still drifts, and let the user pick. If all three drift on the same point, that point is under-written: strengthen it by repetition across modules and a negative attached to that point, then generate three again. When the user wants the same person across images, the same reference image rides along on all three. Three-at-a-time applies only on an explicit image request. Open `generation-feedback.md` in this skill folder  before comparing generations.

## Study new works on the site

- Open `study-method.md` in this skill folder  before any study round, distillation pass or coverage report, and follow it.

## Websites

- [True JPEG](https://truejpeg.com/) for studying published works with their full prompts. Carry the baseline count and fingerprint tags into the browser session, and verify each new work's model, size and full prompt text there.

## Alternatives for better results

- Freeze 人物, 身材 and 皮肤 modules word for word across a set and rotate only scene modules when the user wants the same prototype in different settings.

## Reference files

- `study-method.md` in this skill folder holds portraits-only scope, fingerprinting new works, live-browser dispatch, image fetching, the self-improvement loop, coverage reporting and the watermark correction. Open it  before any study round, distillation pass or coverage report.
- `skin-evidence.md` in this skill folder holds the sampled skin evidence, template generations and counterexamples. Open it  when a skin claim is questioned, when studying new works, or when a generation's skin drifts beyond the main rules.
- `stockings.md` in this skill folder holds the No.028 plus No.166 layered stockings description, the two sheen variants and the propagate-a-change rule. Open it  whenever stockings are in frame or the user changes a stockings element.
- `generation-feedback.md` in this skill folder holds corrections from checked generations, including model priors, highlight and stocking-top behaviour, gaze and person-share drift. Open it  when the user asks to generate, when comparing generations against a prompt, or when a generation drifts unexplained.
- `scripts/check_prompt.py` in this skill folder is the pre-delivery checker. Run it on the saved prompt file before every delivery.
