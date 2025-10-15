(define twoOperatorCalculator 
    (lambda (lst)
        (cond
            ((not (list? lst)) #f)
            ((eq? (length lst) 1) (car lst))
            ((eq? '+ (cadr lst)) (twoOperatorCalculator  (cons (+ (car lst) (caddr lst)) (cdddr lst))))
            ((eq? '- (cadr lst)) (twoOperatorCalculator  (cons (- (car lst) (caddr lst)) (cdddr lst))))
        )
    )
)


(define fourOperatorCalculator 
    (lambda (lst)
        (cond
            ((eq? (length lst) 1) lst)
            ((eq? '* (cadr lst)) (fourOperatorCalculator (cons (* (car lst) (caddr lst)) (cdddr lst))))
            ((eq? '/ (cadr lst)) (fourOperatorCalculator (cons (/ (car lst) (caddr lst)) (cdddr lst))))
            (else (cons (car lst) (fourOperatorCalculator (cdr lst))))
        )
    )
)


(define calculatorNested 
    (lambda(lst)
		(cond
            ((null? lst) #f)

            ((and (not (list? (car lst))) (not (null? (cdr lst)))) ; car -> number & cdr -> NOT NULL
                (cons (car lst) (cons (cadr lst) (calculatorNested (cddr lst))))
            )

            ((and (list? (car lst)) (not (null? (cdr lst)))) ; car -> list &  cdr -> NOT NULL
                (cons (twoOperatorCalculator (fourOperatorCalculator (calculatorNested (car lst)))) (cons (cadr lst) (calculatorNested (cddr lst))))
            )  

            ((and (list? (car lst)) (null? (cdr lst))) ; car -> list & cdr -> NULL
                (list (twoOperatorCalculator (fourOperatorCalculator (calculatorNested (car lst)))))
            )
            
            (else (list (car lst))) ; car -> number & cdr -> NULL
        )
    )
)


(define checkOperators
    (lambda (lst)
        (cond
            ((or (not (list? lst)) (null? lst) ) #f) ; empty & not list

            ((and (number? (car lst)) (null? (cdr lst))) #t) ; list with one element

            ((and (list? (car lst)) (null? (cdr lst))) (checkOperators (car lst))) ; nested list

            ((and (number? (car lst)) (or (eq? '+ (cadr lst)) (eq? '* (cadr lst)) (eq? '- (cadr lst)) (eq? '/ (cadr lst)))) ; (5 + ...)
                (checkoperators (cddr lst))
            ) 

            ((and (list? (car lst)) (or (eq? '+ (cadr lst)) (eq? '* (cadr lst)) (eq? '- (cadr lst)) (eq? '/ (cadr lst)))) ; ((5 + ...) + ...)
                (and (checkOperators (car lst)) (checkOperators (cddr lst)))
            ) 

            (else #f)
        )
    )
)

(define calculator
    (lambda (lst)
        (if (not(checkOperators lst) )
            #f
            (twoOperatorCalculator (fourOperatorCalculator(calculatorNested lst)))
        )
    )
)







