def bilingual_letter(employee_name: str, branch: str, effective_date: str) -> dict:
    """One fact set, two languages. Draft only — HR approves before anything is sent."""
    return {
        "en": (f"Dear {employee_name}, your branch transfer to {branch} "
               f"is proposed effective {effective_date}, subject to HR approval."),
        "ar": (f"عزيزي {employee_name}، يُقترح نقلك إلى فرع {branch} "
               f"اعتبارًا من {effective_date}، وذلك بعد اعتماد إدارة الموارد البشرية."),
        "status": "draft_pending_human_approval",
    }
