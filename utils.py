from typing import Any, Optional, Sequence


def calculate_average(numbers: Optional[Sequence[float]]) -> float:
    """숫자 목록의 평균을 계산한다.

    Args:
        numbers: 평균을 구할 숫자들의 시퀀스(list 등). None이나 빈 시퀀스도 허용된다.

    Returns:
        float: 숫자들의 산술 평균. numbers가 비어 있거나 None이면 0.0을 반환한다.

    Examples:
        >>> calculate_average([1, 2, 3])
        2.0
        >>> calculate_average([])
        0.0
    """
    # 빈 리스트나 None이 들어오면 0으로 나누기(ZeroDivisionError)가 발생하므로 0.0을 반환
    if not numbers:
        return 0.0
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)


def get_user_name(user: Optional[dict[str, Any]]) -> str:
    """사용자 정보 딕셔너리에서 이름을 꺼내 대문자로 반환한다.

    Args:
        user: "name" 키를 가진 사용자 정보 dict.

    Returns:
        str: 대문자로 변환한 사용자 이름. user가 dict가 아니거나, "name" 키가
        없거나, 그 값이 문자열이 아니면 빈 문자열("")을 반환한다.

    Examples:
        >>> get_user_name({"name": "alice"})
        'ALICE'
        >>> get_user_name(None)
        ''
    """
    # user가 None/dict가 아니거나 "name" 키가 없거나 값이 문자열이 아니면
    # TypeError / KeyError / AttributeError가 발생하므로 빈 문자열을 반환
    if not isinstance(user, dict):
        return ""
    name = user.get("name")
    if not isinstance(name, str):
        return ""
    return name.upper()
