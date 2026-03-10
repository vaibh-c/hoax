from typing import Dict, Any, Tuple
import asyncio

class BaseAgent:
    name = "BaseAgent"
    
    async def execute(self, *args, **kwargs) -> Tuple[Dict[Any, Any], bool]:
        """
        Execute agent task. 
        Returns (results_dict, is_valid_bool)
        """
        raise NotImplementedError
