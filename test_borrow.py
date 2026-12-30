from borrow import can_borrow

try:
    assert can_borrow(2) is True, "借 2 件應該可以，程式卻拒絕了。"
    print("借 2 件通過")
except AssertionError as error:
    print("未通過", error)

try:
    assert can_borrow(3) is True, "借 3 件應該可以，程式卻拒絕了。"
    print("借 3 件通過")
except AssertionError as error:
    print("未通過", error)

try:
    assert can_borrow(4) is False, "借 4 件超過上限，程式卻允許了。"
    print("借 4 件通過")
except AssertionError as error:
    print("未通過", error)
