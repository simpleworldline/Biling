import logging
from openai import OpenAI, RateLimitError, APIError
from typing import List, Optional

from src.config import OPENAI_API_KEY, OPENAI_API_BASE

logger = logging.getLogger(__name__)

class AIService:
    """AI服务 - 处理所有AI相关的内容生成和分析"""
    
    def __init__(self):
        if not OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is not configured")
        
        self.client = OpenAI(
            api_key=OPENAI_API_KEY,
            base_url=OPENAI_API_BASE
        )
        self.model = "gpt-3.5-turbo"
        logger.info(f"AIService initialized with model: {self.model}")
    
    async def generate_outline(self, hook: str, genre: str, ending: Optional[str] = None) -> str:
        """
        生成大纲 - 根据核心灵感生成【起】【承】【转】【合】四阶段大纲
        
        Args:
            hook: 核心灵感
            genre: 创作流派
            ending: 预期结局（可选）
            
        Returns:
            生成的大纲文本
        """
        if not hook or not hook.strip():
            raise ValueError("Hook cannot be empty")
        
        system_prompt = """你是一个专业的网文编剧。你需要根据用户提供的核心灵感（Hook）、流派和预期结局，
生成一个包含【起】【承】【转】【合】四阶段的精简大纲。

格式要求：
【起】：开局设定，主人公出场，引入核心矛盾
【承】：剧情发展，建立故事世界观，推进主线
【转】：剧情转折，反转或升级，引向高潮
【合】：结局呈现，问题解决，主题升华

请确保大纲逻辑清晰、环节紧凑。"""
        
        user_message = f"""
请为以下网文创意生成大纲：
- 核心灵感：{hook}
- 流派：{genre}
{f"- 预期结局：{ending}" if ending else ""}

请按照【起】【承】【转】【合】四个阶段生成详细大纲，每个阶段200-300字。
"""
        
        try:
            logger.info(f"Generating outline for hook: {hook[:50]}...")
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            
            result = response.choices[0].message.content
            logger.info("Outline generated successfully")
            return result
        except RateLimitError:
            logger.error("Rate limit exceeded")
            raise Exception("API rate limit exceeded. Please try again later.")
        except APIError as e:
            logger.error(f"API error: {str(e)}")
            raise Exception(f"OpenAI API error: {str(e)}")
        
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.7
        )
        
        return response.choices[0].message.content
    
    async def generate_chapter(
        self,
        title: str,
        scene_desc: str,
        characters: List[str],
        emotional_goal: str,
        previous_context: Optional[str] = None,
        author_style: Optional[str] = None
    ) -> str:
        """Generate chapter content based on description"""
        
        system_prompt = f"""你是一个专业的网文作者。你需要根据章节描述和前文背景，
生成精彩的网文内容。

{f"作者风格参考：{author_style}" if author_style else ""}

要求：
1. 字数在800-2000字之间
2. 保持前文的人物性格和世界观设定一致
3. 确保情感目标清晰
4. 遵循网文创作的节奏和语言风格"""
        
        user_message = f"""
请生成以下章节内容：
- 章节标题：{title}
- 场景描述：{scene_desc}
- 出场人物：{', '.join(characters)}
- 情感目标：{emotional_goal}
{f"- 前文背景：{previous_context[:500]}" if previous_context else ""}
"""
        
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.8
        )
        
        return response.choices[0].message.content
    
    async def optimize_text(
        self,
        text: str,
        optimization_type: str,  # "correct", "optimize", "style"
        style_hint: Optional[str] = None,
        option_type: str = "conservative"  # "conservative" or "aggressive"
    ) -> dict:
        """Optimize text with different strategies"""
        
        if optimization_type == "correct":
            system_prompt = """你是一个专业的编辑。你需要修正以下文本中的：
            1. 错别字
            2. 错误标点
            3. 明显语病
            保持原句结构和字数大致不变。"""
        elif optimization_type == "optimize":
            if option_type == "conservative":
                system_prompt = """你是一个专业的编辑。你需要在不改变原意的原则下，
增强以下文本的画面感、情绪张力或逻辑流畅度。
修改幅度应该保持在20-30%之间。"""
            else:  # aggressive
                system_prompt = """你是一个专业的编辑。你需要进行大幅度的文笔优化，
在不改变原意的原则下，增强以下文本的画面感、情绪张力或逻辑流畅度。
可以进行50%以上的改写。"""
        elif optimization_type == "style":
            system_prompt = f"""你是一个专业的编辑。你需要将以下文本改成{style_hint}的风格。
常见风格包括：
- 更有网感：加入网络用语和吐槽元素
- 更严肃文学：使用文学化的表达
- 更古风古韵：使用古文表达和意象
- 更幽默吐槽：增加幽默和自嘲元素"""
        
        user_message = f"请{optimization_type}以下文本：\n\n{text}"
        
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.7
        )
        
        return {
            "original": text,
            "optimized": response.choices[0].message.content,
            "type": option_type
        }
    
    async def check_consistency(
        self,
        chapter_content: str,
        characters: List[dict],
        world_settings: List[dict],
        previous_chapters: Optional[List[str]] = None
    ) -> dict:
        """Check for consistency issues"""
        
        system_prompt = """你是一个专业的网文编辑。你需要检查以下内容是否存在逻辑问题：
1. 死掉的角色突然说话
2. 距离/能力超纲
3. 战力数值崩坏
4. 时间线跳跃错误
5. 外貌/性格突变
6. 已死亡角色误复活

请以JSON格式返回检查结果。"""
        
        characters_info = "\n".join([f"- {c['name']}: {c.get('description', '')}" for c in characters])
        settings_info = "\n".join([s for s in world_settings])
        
        user_message = f"""
请检查以下章节内容的一致性：

【章节内容】
{chapter_content[:1500]}

【角色设定】
{characters_info}

【世界观设定】
{settings_info}

{f"【前文内容】{previous_chapters[-1][:500] if previous_chapters else ''}" if previous_chapters else ""}

请返回JSON格式的检查报告。
"""
        
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.3
        )
        
        return {
            "report": response.choices[0].message.content
        }
    
    async def generate_inspiration_branches(
        self,
        stuck_content: str,
        characters: List[dict],
        previous_context: str
    ) -> dict:
        """Generate 3 different plot direction suggestions"""
        
        system_prompt = """你是一个创意网文编剧。用户在某个情节点卡住了。
你需要提供3个风格迥异的后续走向：
1. 爽文打脸流
2. 悬疑反转流
3. 情感爆发流

每个方向都应该有500字左右的具体情节建议。"""
        
        characters_info = "\n".join([f"- {c['name']}: {c.get('description', '')}" for c in characters])
        
        user_message = f"""
【当前卡住的情节】
{stuck_content}

【相关角色】
{characters_info}

【前文背景】
{previous_context[:500]}

请为我提供3个不同风格的后续走向建议。每个建议都要详细说明剧情走向和影响。
"""
        
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.8
        )
        
        return {
            "branches": response.choices[0].message.content
        }
