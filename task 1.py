book_profile = {
"title": "Основи програмування",
"author": "Іван Петренко",
"year": 2023,
"publisher_info": {
"name": "Наукова думка",
"city": "Київ",

"book_genre": "Навчальний посібник"
}
}
book_title = book_profile ["title"]
book_author = book_profile ["author"]
print("Назва книжки:", book_title)
print("Автор книжки:", book_author)
publisher_name = book_profile ["publisher_info"] ["name"]
print("Назва редакції:", publisher_name)
city_name = book_profile ["publisher_info"] ["city"]
print("Книга", book_title, "автор", book_author, "була видана у місті", city_name)
if "year" in book_profile:
    print ("Рік публікації:", book_profile ["year"])
else:
    print("Рік видання невідомий")
if book_profile["publisher_info"]["book_genre"] == "Навчальний посібник":
    print("Призначено для групи 4мсо")
else:
    print("Не призначено для групи 4мсо")