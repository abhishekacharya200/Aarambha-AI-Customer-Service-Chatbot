from nlu.prompts import RESPONSE_SYSTEM_PROMPT


class PromptBuilder:
    def build_response_prompt(
        self,
        message: str,
        history: list[dict],
        intent: str,
        tool_result: str,
    ) -> tuple[str, str]:
        system = RESPONSE_SYSTEM_PROMPT

        lines = []
        for turn in history[-6:]:
            role = 'User' if turn['role'] == 'user' else 'Assistant'
            lines.append(f'{role}: {turn["content"]}')

        if tool_result:
            lines.append(f'<retrieved_information>{tool_result}</retrieved_information>')

        lines.append(f'User: {message}')
        lines.append('Assistant:')

        return system, '\n'.join(lines)
