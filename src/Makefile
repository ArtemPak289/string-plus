# Пути
SRC_DIR     = .
OBJ_DIR     = obj

# Компилятор и флаги
CC          = gcc
CFLAGS      = -Wall -Wextra -Werror -std=c11 $(shell pkg-config --cflags check)
GCOV_FLAGS  = --coverage
MATH_FLAGS  = -lm
CHECK_FLAGS = $(shell pkg-config --libs check)

# Исходники и объектники
SRC_FILES   = s21_string.c s21_sprintf.c s21_string_bonus.c s21_sscanf.c s21_another_string.c
SRCS        = $(addprefix $(SRC_DIR)/,$(SRC_FILES))
OBJS        = $(addprefix $(OBJ_DIR)/,$(SRC_FILES:.c=.o))
HEADER      = s21_string.h

# Тесты
TEST_SRC        = s21_string_test.c
TEST_OBJ        = $(OBJ_DIR)/s21_string_test.o
TEST_EXEC       = $(OBJ_DIR)/s21_string_test

COMP_TEST_SRC   = s21_comprehensive.c
COMP_TEST_OBJ   = $(OBJ_DIR)/s21_comprehensive.o
COMP_TEST_EXEC  = $(OBJ_DIR)/s21_comprehensive_test

# Библиотека
LIB_NAME    = s21_string.a
GCOV_OBJ    = $(SRC_FILES:.c=_gcov.o)
GCOV_EXEC   = $(OBJ_DIR)/s21_string_test_gcov

.PHONY: all clean test test_comprehensive test_all gcov_report help

all: $(LIB_NAME)

# Библиотека
$(LIB_NAME): $(OBJS)
	ar rcs $@ $^
	ranlib $@

# Компиляция объектников
$(OBJ_DIR)/%.o: $(SRC_DIR)/%.c $(HEADER)
	@mkdir -p $(OBJ_DIR)
	$(CC) $(CFLAGS) -c $< -o $@

# Тесты
test: $(LIB_NAME) $(TEST_OBJ)
	$(CC) $(CFLAGS) $(TEST_OBJ) $(LIB_NAME) $(CHECK_FLAGS) -o $(TEST_EXEC)
	./$(TEST_EXEC)

test_comprehensive: $(LIB_NAME) $(COMP_TEST_OBJ)
	$(CC) $(CFLAGS) $(COMP_TEST_OBJ) $(LIB_NAME) $(CHECK_FLAGS) -o $(COMP_TEST_EXEC)
	./$(COMP_TEST_EXEC)

test_all: test test_comprehensive

# Покрытие кода
gcov_report: clean
	@mkdir -p $(OBJ_DIR)
	$(CC) $(CFLAGS) $(GCOV_FLAGS) -c s21_string.c -o $(OBJ_DIR)/s21_string.o
	$(CC) $(CFLAGS) $(GCOV_FLAGS) -c s21_sprintf.c -o $(OBJ_DIR)/s21_sprintf.o
	$(CC) $(CFLAGS) $(GCOV_FLAGS) -c s21_string_bonus.c -o $(OBJ_DIR)/s21_string_bonus.o
	$(CC) $(CFLAGS) $(GCOV_FLAGS) -c s21_sscanf.c -o $(OBJ_DIR)/s21_sscanf.o
	$(CC) $(CFLAGS) $(GCOV_FLAGS) -c s21_another_string.c -o $(OBJ_DIR)/s21_another_string.o
	ar rcs $(LIB_NAME) $(OBJ_DIR)/*.o
	ranlib $(LIB_NAME)
	$(CC) $(CFLAGS) $(GCOV_FLAGS) $(TEST_SRC) $(LIB_NAME) $(CHECK_FLAGS) -o $(GCOV_EXEC)
	./$(GCOV_EXEC)
	gcov $(SRC_DIR)/*.c
	@if command -v lcov >/dev/null 2>&1; then \
		lcov -t "s21_string_full" -o coverage.info -c -d . --no-external; \
		genhtml -o gcov_report coverage.info; \
	else \
		echo "Установите lcov (brew install lcov)"; \
	fi


# Очистка
clean:
	rm -rf $(OBJ_DIR) *.gcno *.gcda *.gcov *.info gcov_report
	rm -f $(LIB_NAME)

help:
	@echo "Доступные цели:"
	@echo " make - сборка библиотеки"
	@echo " make test - запуск базовых тестов"
	@echo " make test_comprehensive - запуск расширенных тестов"
	@echo " make test_all - запуск всех тестов"
	@echo " make gcov_report - отчёт покрытия кода"
	@echo " make clean - очистка проекта"
	@echo " make help - показать справку"
