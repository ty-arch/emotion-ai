def detect_emotion(text: str) -> dict:
    """
    检测文本的情感
    
    Args:
        text: 要分析的文本
    
    Returns:
        包含情感类型和置信度的字典
    """
    # 简单的情感分析逻辑
    # 实际项目中可以使用更复杂的模型，如 NLTK、spaCy 或 Hugging Face 模型
    
    # 情感关键词词典
    positive_words = ["happy", "joy", "love", "excited", "great", "good", "wonderful"]
    negative_words = ["sad", "angry", "hate", "disappointed", "bad", "terrible", "upset"]
    neutral_words = ["okay", "fine", "alright", "average", "normal"]
    
    # 转换为小写以便匹配
    text_lower = text.lower()
    
    # 计算情感得分
    positive_score = sum(1 for word in positive_words if word in text_lower)
    negative_score = sum(1 for word in negative_words if word in text_lower)
    neutral_score = sum(1 for word in neutral_words if word in text_lower)
    
    # 确定主导情感
    if positive_score > negative_score and positive_score > neutral_score:
        emotion = "positive"
        confidence = min(positive_score / max(positive_score + negative_score + neutral_score, 1), 0.99)
    elif negative_score > positive_score and negative_score > neutral_score:
        emotion = "negative"
        confidence = min(negative_score / max(positive_score + negative_score + neutral_score, 1), 0.99)
    else:
        emotion = "neutral"
        confidence = min(neutral_score / max(positive_score + negative_score + neutral_score, 1), 0.99)
    
    return {
        "emotion": emotion,
        "confidence": round(confidence, 2)
    }
