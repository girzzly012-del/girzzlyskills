# Generation feedback corrections

From ten Doubao generations checked against their originals on 2026-12-18. Systematic gaps and the writing fixes:

- **Establish the generation conditions before attributing a cause**: model and channel, what any reference image covered (face only or the whole original), whether beautify or prompt-expansion toggles were on, and ratio or seed when known. Ask when a condition is unknown instead of assuming it. A face-only reference cannot explain scene, outfit and background structure holding, and toggles the user says were off rule that explanation out, so credit and blame go to the prompt, the reference scope and the model prior only as the established conditions allow. Compare like with like on count too, since one generated image is not comparable to a published work picked from a pool.
- **Doubao/Seedream prior is doll-face + glossy**: heavy pink blush, water-glow skin, clean HD, saturated colour. Counter harder than the truejpeg baseline: blush written as faint and local (never 大面积粉色腮红）, lips matte-pink not 水光， skin degradation repeated in 场景/光线/质感 (noise, JPEG, soft focus, low saturation), garment colours anchored pale/desaturated with a saturation negative （不要饱和的粉）.
- **Cold-white repetition whitens nude stockings**: repeating 冷白皮肤 under 肉色丝袜 rendered legs near-white and glossy. For nude stockings, state the stocking's own warm-nude tone as a colour separate from skin, cap highlight brightness （高光是肤色亮部、不是白色）, and repeat 肉色 in 场景/服装/面料质感 like 166 repeats 灰裸色.
- **Highlight lines render thinner and whiter than written** even for soft-sheen: write width in relative terms （高光带宽约大腿宽度的三分之一） and colour （肤色/烟灰色亮部，不要白色亮线）.
- **Left/right hands mirror easily**: name hands by screen side （画面左侧的手/画面右侧的手）, not anatomical left/right.
- **Stocking top band appears** where skirt meets thigh (white-sofa, fur-mirror): add explicit 连裤袜腰头藏在裙内、大腿上没有袜口分界线 in 服装 and 面料质感.
- **Camera angle drifts toward eye level** (dim selfie): quantify with head-to-knee size ratio and arm foreshortening, repeat 俯拍 in 场景/姿态/相机.
- **Small props shrink or mutate** (store phone became a tiny flip phone): give prop size relative to hand （手机长约手掌一点五倍）.
- **Gaze direction drifts** to downcast or camera even when written once, so repeat the gaze in 场景 and 表情.
- **Person-share renders larger than written**, with a quantified 六成 coming back at about eight成, so pair person-share with an explicit background-share floor （背景占四成以上） and a head-position anchor.
- What held across both generation comparisons, the ten Doubao generations of 2026-12-18 and three self-authored prompts on 2026-12-20: scene identity, outfit sets, background density, pose, props and geometry. Face doll-ification, porcelain skin, weak degradation and enlarged blush drifted in all three of the later set, and soft-sheen highlight still narrowed to a bright shin line and a stocking-top colour break still appeared despite the width quantification and band negative above. Structure works, and colour, gloss and face realism are where this model needs heavier counter-writing than truejpeg's own.

