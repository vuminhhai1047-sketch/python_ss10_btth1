

# Phân tích:
# input: Input theo đề bài là những gì nhập số lượng là đều int , và số tiền thì phải float
# output : Output là Hệ thống phải báo lỗi và không thực hiện thao tác , mã sản phẩm không tồn tại trong giỏ hàng , nhập lựa chọn không phải số từ 1 - 5 hoặc nhập chữ
# Cách sử dụng các phương thức , hàm , kiểm tra dữ liệu hợp lệ và các bước thực hiện chương trình
# Thì ban đầu muốn sử dụng phương thức như isdigit() , thì mình phải nhập vào dữ liệu string , nếu là isdigit là False thì sẽ sai chức năng
# và else thì mình sẽ ép chuỗi sang kiểu dữ liệu int
# Kiểm tra dữ liệu hợp lệ là nếu bạn nhập số mà đang có kiểu dữ liệu là string thì là sai 
# Thiết kế thuật toán : Viết Pseudocode hoặc mô tả luồng thực thi
# While True:
    # chọn chức năng
    # chọn 1 :
        # Thì print ra các sản phẩm trong dữ liệu mẫu cho sẵn
        # Và tính toán tổng số tiền , và số lượng có trong giỏ hàng
    # chọn 2:
        # Thì ban đầu như yêu cầu đề bài , thì nếu nhập trùng mã thì phải + dồn sản phẩm vào trùng mã
        # thì sẽ phải cần duyệt 1 vòng for có index  và value vì nó tiện ích
        # rồi thì nếu trùng thì nhập số lượng sản phẩm : rồi value[2] += quantity_input
        # Còn không trùng thì bắt đầu nhập tên sản phẩm và số lượng đơn giá , xong rồi thì append , hoặc extend vào cart_items
    # Chọn 3 :
        # Thì nếu nhập mã có tròng cart_items thì sẽ update nó bằng cái value[2] vì số lượng ở index số 2
        # còn ko có mã trong cart_items thì báo không có mã trong kho
    # Chọn 4:
        # Nếu nhập mã có trong cart_items thì sẽ remove bằng pop(index - 1 ) vì index của vòng lặp mình được bắt đầu bằng 1
        # còn không có thì cũng như case 3 thông báo ra là không có mã này trong kho thôi
    # chọn 5 thì thoát chương trình



cart_items = [
        ["P001", "Dien thoai iPhone 15", 1, 25000000],
        ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print('=' * 50)
    print('1.Xem chi tiết giỏ hàng & Tính tổng tiền')
    print('2.Thêm sản phẩm mới / Cộng dồn số lượng')
    print('3.Cập nhật số lượng của một sản phẩm')
    print('4.Xóa sản phẩm khỏi giỏ hàng')
    print('5.Thoát chương trình')
    print('=' * 50 )
    while True:
        choice = input('Mời bạn cọn chức năng (1-5):')
        if choice.isdigit() == False:
            print('Bạn nhập sai yêu cầu - Xin vui lòng nhập lại')
        else:
            choice = int(choice)
            break
    match choice:
        case 1:
            total_products = 0
            total_price2 = 0
            print('=' * 50)
            print(f"{'STT':<5}{'Mã SP':<10}{'Tên Sản Phẩm':<25}{'SL':<5}{'Đơn Giá':<15}{'Thành Tiền':<15}")
            for index , value in enumerate(cart_items , start = 1 ):
                id = value[0]
                name_products = value[1]
                quantity = value[2]
                price = value[3]
                price = int(price)
                quantity = int(quantity)
                total_price = price * quantity
                total_products += int(quantity)
                total_price2 += int(total_price)
                print(f"{index :<5}{id :<10}{name_products :<25}{quantity :<5}{price :<15}{total_price :<15}")
            print('=' * 50)
            print('=> Tổng số lượng sản phẩm trong giỏ:' , total_products)
            print('=> TỔNG TIỀN THANH TOÁN' , total_price2)
        case 2:
            total_price = 0
            found = False
            id_input = input('Nhập mã sản phẩm:')
            for index , value in enumerate(cart_items , start = 1 ):
                if id_input == value[0]:
                    found = True
                    quantity_input = int(input('Mời nhập số lượng sản phẩm:'))
                    value[2] += quantity_input
                    print('Bạn đã thêm số lượng sản phẩm - Vì đã có mã sản phẩm này')
            if found == False:
                name_products_input = input('Nhập tên sản phẩm:')
                quantity_input = int(input('Nhập số lượng sản phẩm:'))
                price_input = float(input('Nhập đơn giá sản phẩm:'))
                cart_items.append([id_input , name_products_input , quantity_input , price_input])
                print('Bạn đã thêm thành công sản phẩm mới')
        case 3:
            found = False
            find_id_update = input('Nhập mã sản phẩm để cập nhật:')
            for index , value in enumerate(cart_items , start = 1 ):
                if find_id_update == value[0]:
                    quantity_update = int(input('Nhập số lượng sản phẩm cần cập nhật:'))
                    value[2] = quantity_update
                    print(f'Bạn đã cập nhật thành công số lượng sản phẩm của {value[1]}')
                    found = True
            if found == False:
                print('Không tìm thấy mã sản phầm trong kho hàng')
        case 4:
            found = False
            find_id_delete = input('Nhập mã sản phẩm mà bạn muốn xóa:')
            for index , value in enumerate(cart_items , start = 1 ):
                if find_id_delete == value[0]:
                    del_products = cart_items.pop(index - 1)
                    print('Bạn đã xóa thành công sản phẩm:' , del_products)
                    found = True
            if found == False:
                print('Không tìm thấy mã sản phẩm bạn muốn xóa')
        case 5:
            print('Thoát chương trình')
            break
        case _:
            print('Bạn nhập sai cú pháp để chọn chức năng xin vui lòng nhập lại.')



