# 用户风格库（已用过的艺术风格）

用户已用过以下风格做知识卡片。用户说"XX风格"时，直接按对应条目执行。混合方案 = Seedream 生成背景 + HTML 叠字。

## 风格清单

### 1. 深色科技（dark-tech）— 用户最常用/默认
- 深蓝紫渐变 + 玻璃拟态卡片 + 流光标题（青→紫渐变文字）
- HTML 特征：`background:linear-gradient(160deg,#0b1026,#131a3a,#1b1040)`，标题 `-webkit-background-clip:text` 渐变，feat 卡片半透明白 + `backdrop-filter:blur`
- 适合：AI/科技/效率类内容

### 2. 波普（pop）— 撞色漫画感
- 高饱和撞色（亮黄#FFD700/大红#FF3B30/宝蓝#007AFF/粉#FF6B9D/绿#7CFC00）+ Ben-Day 圆点 + 粗黑描边 + 硬阴影 + 元素旋转错位
- HTML 特征：`border:5px solid #111`、`box-shadow:7px 7px 0 #111`、`transform:rotate(±2deg)`、标题 `-webkit-text-stroke` 黑描边 + 红硬阴影
- 已有背景：`work/bg_pop_1080.png`
- 适合：年轻、吸睛、趣味内容

### 3. 赛博酷炫（cyber）— 霓虹科技
- 霓虹青#00e5ff/紫#a855f7/深蓝黑 + 发光边框 + 文字光晕（多层 text-shadow）
- HTML 特征：卡片 `border:2px solid rgba(0,229,255,.35)` + `box-shadow:0 0 26px rgba(0,229,255,.12)`，标题多层 `text-shadow` 霓虹
- 已有背景：`work/bg_1080.png`
- 适合：技术、GitHub、硬核内容

### 4. 蒸汽波（vaporwave）— 复古未来
- 粉#ff71ce/蓝#01cdfe/紫#b967ff/绿#05ffa1 + 透视网格 + 落日 + 霓虹光晕
- HTML 特征：标题多层霓虹 `text-shadow`（白→粉→蓝→紫），卡片霓虹描边，Star 标签渐变底
- 已有背景：`work/bg_vapor_1080.png`
- 适合：怀旧、音乐、潮流内容

### 5. 玻璃拟态（glassmorphism）— 毛玻璃
- 彩色模糊光球背景 + 半透明白卡片 `backdrop-filter:blur(22px) saturate(160%)` + 白色细描边 + `inset 0 1px 0` 内高光 + 斜向反光条
- 已有背景：`work/bg_glass_1080.png`
- 适合：通透高级感

### 6. 包豪斯（bauhaus）— 现代主义
- 三原色红#E03A3E/黄#F4D03F/蓝#1C5AA3 + 黑白灰 + 几何形状（圆/三角/方块）+ 直角 + 硬阴影 + 粗黑线
- HTML 特征：几何装饰 div（圆形/三角 border-trick/方块），卡片 `border:3px solid #111` + `box-shadow:5px 5px 0 #111`，排名徽章三原色轮换
- 已有背景：`work/bg_bauhaus_1080.png`
- 适合：设计、教育、技术（简洁有力）

## 其他候选风格（用户未用但可做）
孟菲斯、国潮、Art Deco、酸性设计、水墨国风、像素风、Y2K、浮世绘、极简杂志

## 背景图路径说明
- 背景图缓存于 `./work\bg_*.png`，可复用。
- 生成新背景：`python gen_ark.py --prompt "..." --size 1440x2560 --out <dir>`，PIL 缩放到 1080x1920 再叠字。
