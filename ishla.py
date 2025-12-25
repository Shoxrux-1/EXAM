from link import *
def catalog():
    print("""
            0-chiqish
            1-kiritish
            2-oqish
            3-ochirish
            4-ozgartirish""")
    while True:
        choice = int(input("Tanlang: "))
        if choice == 0:
            break
        elif choice == 1:
            add_car('Cobalt', 3, 2024, 13000, False)
            add_car('Malibu', 4, 2007, 5000, False)
            add_car('Captiva', 3, 2025, 50000, False)
            add_car('Malibux', 4, 2023, 20000, False)
            add_car('Equinox', 3, 2022, 24000, False)
            add_car('Nexia', 4, 2018, 20000, False)
        elif choice == 2:
            read_cars()
        elif choice == 3:
            ochirish = input("id kiriting: ")
            delete_car(ochirish)
        elif choice == 4:
            ozgar = input("qancha: ")
            ozgar2 = input("id kiriting: ")
            update_price(ozgar,ozgar2)
        # elif choice == 5:
        #     get_sales_view()
        else:
            print("hatolik qayta urining")

catalog()