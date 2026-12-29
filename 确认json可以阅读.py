import json
with open("meta.json","r") as files:
    file=None
    try:file=json.load(files)
    except Exception as e:print(e)
    if file:print(file)
    else:
        print("不合法")
        with open("meta.json","w") as filess:
            f={
      "assignment": "creative", "level": "undergrad", "type": "html",
      "title":"学科心语",
      "members": [
        {"name": "黄若出", "role": "代码审查和鞭打AI"},
        {"name": "肖羽柯", "role": "主策划，PPT制作"},
        {"name": "马小雅", "role": "功能组装和反复调试，小组汇报"},
        {"name": "黄何宇", "role": "AI支持"},
        {"name": "韩东霖", "role": "反馈游戏游玩体验"}],
      "repo": "https://github.com/HRc-create/Subject-Galgame",
      "date": "2026-12-28", "summary": "我们使用Galgame的玩法来做学习工具。我们把语数英等七个学科拟人化，做成了七个性格各异的角色。用户在学习时，不仅能通过答题提升“知识掌握度”，还能通过互动提升角色的“好感度”。简单来说，就是让你在“谈恋爱”的氛围里，不知不觉完成复习和错题订正。",
      "consent": True
    }
            filess.write(json.dumps(f))
            print("覆盖了")
