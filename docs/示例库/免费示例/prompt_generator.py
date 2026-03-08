# 免费示例：提示词生成器

这是一个免费的提示词生成器基础版本。

## 使用方法

```python
from prompt_generator import PromptGenerator

# 创建生成器
generator = PromptGenerator()

# 生成基础提示词
prompt = generator.generate(
    task="写一篇博客",
    context="职场发展",
    format="markdown"
)

print(prompt)
```

## 输出示例

```
请帮我写一篇关于[主题]的博客文章。

背景：职场发展
要求：
- 用Markdown格式
- 包含实际案例
- 结尾有总结
```

---

⚠️ **进阶功能需要付费**

完整版包含：
- 高级模板库（20+）
- 行业专用提示词
- 一键生成功能

**请到知识星球查看完整代码：**
📍 [AI提示词研究所](https://wx.zsxq.com/group/48885185411848)
