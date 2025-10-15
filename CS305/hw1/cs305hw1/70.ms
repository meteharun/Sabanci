set note ("This is not a // comment")
set anotherNote ("Neither is /* this */")
Mail from charlie@mail.com:
    // This is a comment // with another comment symbol
    /* Comment with symbols , ; : [ ] @ # $ % & ! */
    /* Nested comments /* like this */
       should work properly */
    send [note] to [(Deniz, deniz@mail.com.tr)]
    send [anotherNote] to [(Ayse, ayse@mail.com)]
end Mail