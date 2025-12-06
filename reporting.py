from typing import Any, Dict

def build_report(pre: Dict[str, Any], post: Dict[str, Any], transforms: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "pre_analysis": pre,
        "post_analysis": post,
        "transforms": transforms,
    }
