# 坦克大战 (Tank Battle Game)

一个使用Python和Pygame开发的经典坦克大战游戏。

## 游戏特性

- 经典的坦克对战游戏玩法
- 玩家控制蓝色坦克对抗红色敌方坦克
- 可破坏和不可破坏的墙壁系统
- 生命值和计分系统
- 平滑的移动和射击机制

## 游戏截图

运行游戏后，你将看到一个经典的坦克大战界面：
- 玩家坦克：蓝色
- 敌方坦克：红色
- 灰色墙：可破坏
- 深灰色墙：不可破坏

## 安装要求

- Python 3.7+
- Pygame 2.0+

## 安装步骤

1. 克隆或下载此仓库：
```bash
git clone https://github.com/你的用户名/tank-battle-game.git
cd tank-battle-game
```

2. 安装依赖：
```bash
pip install -r requirements.txt
```

## 运行游戏

在项目根目录下运行：
```bash
python src/main.py
```

## 游戏操作

### 移动控制
- `↑` 或 `W` - 向上移动
- `↓` 或 `S` - 向下移动
- `←` 或 `A` - 向左移动
- `→` 或 `D` - 向右移动

### 战斗控制
- `空格键` - 发射子弹

### 游戏控制
- `R` - 重新开始游戏（游戏结束时）
- `ESC` - 退出游戏

## 游戏规则

1. 玩家有3条生命
2. 击毁敌方坦克获得100分
3. 被敌方子弹击中会失去一条生命
4. 敌方坦克被击毁后会重新生成
5. 灰色墙可以被子弹破坏，深灰色墙不可破坏
6. 生命值归零时游戏结束

## 项目结构

```
tank-battle-game/
├── src/
│   └── main.py           # 主游戏代码
├── assets/               # 游戏资源（预留）
├── docs/                 # 文档（预留）
├── README.md             # 项目说明
├── LICENSE               # 许可证
├── requirements.txt      # 依赖列表
└── .gitignore           # Git忽略文件
```

## 开发计划

- [ ] 添加音效和背景音乐
- [ ] 改进图形效果（使用精灵图）
- [ ] 添加更多关卡
- [ ] 添加道具系统（护盾、加速等）
- [ ] 添加多人游戏模式
- [ ] 添加排行榜功能

## 贡献指南

欢迎提交问题和拉取请求！如果你想为此项目做出贡献：

1. Fork 本仓库
2. 创建你的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交你的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启一个 Pull Request

## 许可证

本项目采用 MIT 许可证 - 详见 LICENSE 文件

## 致谢

- 感谢 Pygame 团队提供了优秀的游戏开发库
- 灵感来源于经典的坦克大战游戏

## 联系方式

如有问题或建议，欢迎：
- 提交 Issue
- 发送 Pull Request

---

**享受游戏，玩得开心！**
