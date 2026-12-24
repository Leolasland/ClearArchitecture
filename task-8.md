Неожиданно на этот раз мое решение было близко к эталону. 
Реализуя задания по функциональной инъекции зависимостей, мне стало понятно, что довольно часто в работе я сталкиваюсь 
с нарушением Interface Segregation Principle. Например, есть AService который 15 метод (create, update, findById, findAll, 
delete, exportExcel, sendNotification, и тд), где AController использует только 3 метода, а BController 2. В этом плане 
стоит помнить о примере Spring Data, где есть CrudRepository, PagingAndSortingRepository и т.д.