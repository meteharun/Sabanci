(define get-operator ; taken from lecture notes
    (lambda (op) 
        (cond
            ( (equal? op '+) +) 
            ( (equal? op '-) -) 
            ( (equal? op '*) *) 
            ( (equal? op '/) /) 
            ( else ((display "cs305: ERROR \n\n") (repl env)))
        )
  )
)

(define get-value ; taken from lecture notes
    (lambda (var old-env new-env) 
        (cond
        
            ((null? new-env) (display "cs305: ERROR \n\n") (repl old-env))

            ((equal? (caar new-env) var) (cdar new-env))

            (else (get-value var old-env (cdr new-env)))
        )
    )
)

(define extend-env ; taken from lecture notes
    (lambda (var val old-env)
       (cons (cons var val) old-env)
    )
)

(define define-stmt? ; (define symbol number)
    (lambda (e)
        (and (list? e)  (equal? (car e) 'define) (symbol? (cadr e)) (= (length e) 3) )
    )
)

    
(define expr? 
    (lambda (e)
        (or 
            (number? e) 
            (symbol? e)
            (and (list? e) 
                (or (symbol? (car e)) 
                    (operation? e) 
                    (if-stmt? e) 
                    (let-stmt? e) 
                    (lambda? e) 
                    (lambda? (car e))
                )
            )
           
        )
    )
)

(define if-stmt? ; (if (test) (then) (else))
  (lambda (e)
        (and
            (list? e)
            (eq? (car e) 'if)
            (= (length e) 4)
        )
    )
)  

(define operation? ; (+-*/ num num)
    (lambda (e)
        (and 
            (list? e)
            (> (length e) 2)
            (or (eq? '+ (car e)) (eq? '- (car e)) (eq? '* (car e)) (eq? '/ (car e)))
        ) 
    )
)


(define second-stmt-of-let? 
    (lambda (e)
        (and 
            (= (length (car e)) 2)
            (symbol? (caar e))
            (if (> (length e) 1) (second-stmt-of-let? (cdr e)))
        )
    )
)

(define let-stmt? 
    (lambda (e)
        (and
            (eq? (car e) 'let)
            (= (length e) 3)
            (or (eq? (cadr e) '() ) (second-stmt-of-let? (cadr e)))
        )
    )
)

(define second-stmt-of-lambda? 
    (lambda (e)
        (and 
            (list? e)
            (symbol? (car e))
            (or (null? (cdr e)) (second-stmt-of-lambda? (cdr e)))
        )
    )
)

(define lambda? 
    (lambda (e)
        (and 
            (list? e) 
            (eq? 'lambda (car e)) 
            (expr? (caddr e)) 
            (not (define-stmt? (caddr e)))
            (second-stmt-of-lambda? (cadr e)) 
        )
    )
)




(define s7-interpret 
    (lambda (e env)
        (if (not (expr? e))
            ((display "cs305: ERROR \n\n") (repl env))

            (cond
                ((null? e) e)
                ((number? e) e)
                ((or (eq? e '+) (eq? e '-) (eq? e '*) (eq? e '/) ) (display "cs305: [PROCEDURE]\n\n") (repl env))

                ((symbol? e) (get-value e env env))
                ((not (list? e)) (display "cs305: ERROR \n\n") (repl env))
                ((lambda? e) e)
                ((lambda? (car e))
                    (if (not(eq? (length (cdr e)) (length (cadar e))) )
                        ((display "cs305: ERROR \n\n") (repl env))

                        (let* (
                                (parameters (map s7-interpret (cdr e) (make-list (length (cdr e)) env))) 
                                (new-env (append (map cons (cadar e) parameters) env))
                            )
                            (s7-interpret (caddar e) new-env)
                        )        
                    )

                )

                ((if-stmt? e) 
                    (if (eq? (s7-interpret (cadr e) env) 0)
                            ( s7-interpret (cadddr e) env)
                            ( s7-interpret (caddr e) env)
                    )
                )

                ((let-stmt? e)
                    (let ((vars (map car (cadr e))) (initvals (map cadr (cadr e))))
                        (let ((vals (map (lambda (n) (s7-interpret n env)) initvals)))
                            (let ((new-env (append (map cons vars vals) env)))
                                (s7-interpret (caddr e) new-env)
                            )
				        )
			        )
                )
                
                

                ((operation? e) ; taken from lecture notes
                    (let 
                        ((operands (map s7-interpret (cdr e) (make-list (length (cdr e)) env)))
                        (operator (get-operator (car e))))
                        (apply operator operands)
                    )
                )

                (else (s7-interpret (append (list (get-value (car e) env env)) (cdr e))env ))
            )    
        )
    )
)


(define repl ; taken from lecture notes
    (lambda (env) 
        (let* (
            (dummy1 (display "cs305> "))
            (expr (read))  
            (new-env (if (define-stmt? expr) 
                (extend-env (cadr expr) (s7-interpret (caddr expr) env) env) env)
            ) 
            (val (if (define-stmt? expr)
                    (cadr expr)
                    (s7-interpret expr env)
                 )
            )
            (dummy2 (display "cs305: "))
            (dummy3 (if (lambda? val) (display "[PROCEDURE]") (display val)))
            (dummy4 (newline))
            (dummy4 (newline))
            )
            (repl new-env)
        )
    )
)



(define cs305 (lambda () (repl '())))


