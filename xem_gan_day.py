from collections import deque


class RecentlyViewed:
    def __init__(self, limit=20):
        self._validate_limit(limit)
        self._history = deque(maxlen=limit)

    @staticmethod
    def _validate_limit(limit):
        if type(limit) is not int or limit <= 0:
            raise ValueError('Giới hạn phải là số nguyên dương')

    def view(self, product):
        product = product.strip().upper()
        if not product:
            return
        # Tìm và xóa vị trí cũ: O(N).
        if product in self._history:
            self._history.remove(product)
        # Thêm đầu O(1), tự loại bỏ sản phẩm cũ nhất.
        self._history.appendleft(product)

    def items(self):
        return list(self._history)

    def set_limit(self, limit):
        self._validate_limit(limit)
        # Duyệt từ cũ đến mới để maxlen giữ đúng các mục mới nhất.
        new_history = deque(reversed(self._history), maxlen=limit)
        new_history.reverse()
        self._history = new_history

    def clear(self):
        self._history.clear()


if __name__ == '__main__':
    history = RecentlyViewed(3)
    for product in ('SP01', 'sp02', ' SP03 ', 'SP04', 'SP02', '   '):
        history.view(product)
        print(f'Xem {product!r:<9} -> {history.items()}')
    history.set_limit(2)
    print('Giới hạn 2:', history.items())
    history.set_limit(5)
    history.view('SP09')
    print('Giới hạn 5, xem SP09:', history.items())
