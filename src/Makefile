# Пути
SRC_DIR     = src
OBJ_DIR     = $(SRC_DIR)/obj

# Компилятор и флаги
CC          = gcc
CFLAGS      = -Wall -Wextra -Werror -std=c11
GCOV_FLAGS  = --coverage
MATH_FLAGS  = -lm
CHECK_FLAGS = -lcheck -lm -lpthread -lrt -lsubunit

# Исходники и объектники
SRC_FILES   = s21_string.c s21_sprintf.c s21_string_bonus.c s21_sscanf.c
SRCS        = $(addprefix $(SRC_DIR)/,$(SRC_FILES))
OBJS        = $(addprefix $(OBJ_DIR)/,$(SRC_FILES:.c=.o))
HEADER      = $(SRC_DIR)/s21_string.h

# Тесты
TEST_SRC    = $(SRC_DIR)/s21_string_test.c
TEST_OBJ    = $(OBJ_DIR)/s21_string_test.o
TEST_EXEC   = $(OBJ_DIR)/s21_string_test

COMP_TEST_SRC  = $(SRC_DIR)/s21_comprehensive_test.c
COMP_TEST_OBJ  = $(OBJ_DIR)/s21_comprehensive_test.o
COMP_TEST_EXEC = $(OBJ_DIR)/s21_comprehensive_test

# Библиотека
LIB_NAME    = $(SRC_DIR)/s21_string.a
GCOV_OBJ    = $(SRCS:.c=_gcov.o)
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
	$(CC) $(CFLAGS) $(TEST_OBJ) $(CHECK_FLAGS) $(LIB_NAME) -o $(TEST_EXEC)
	./$(TEST_EXEC)

test_comprehensive: $(LIB_NAME) $(COMP_TEST_OBJ)
	$(CC) $(CFLAGS) $(COMP_TEST_OBJ) $(CHECK_FLAGS) $(LIB_NAME) -o $(COMP_TEST_EXEC)
	./$(COMP_TEST_EXEC)

test_all: test test_comprehensive

# Покрытие кода
%_gcov.o: $(SRC_DIR)/%.c $(HEADER)
	$(CC) $(CFLAGS) $(GCOV_FLAGS) -c $< -o $@

gcov_report: clean $(GCOV_OBJ)
	$(CC) $(CFLAGS) $(GCOV_FLAGS) $(TEST_SRC) $(GCOV_OBJ) $(CHECK_FLAGS) -o $(GCOV_EXEC)
	$(CC) $(CFLAGS) $(GCOV_FLAGS) $(COMP_TEST_SRC) $(GCOV_OBJ) $(CHECK_FLAGS) -o $(OBJ_DIR)/s21_comprehensive_test_gcov
	./$(GCOV_EXEC)
	./$(OBJ_DIR)/s21_comprehensive_test_gcov
	gcov $(SRC_DIR)/*.c
	@if command -v lcov >/dev/null 2>&1; then \
		lcov -t "s21_string_full" -o coverage.info -c -d . --no-external; \
		genhtml -o gcov_report coverage.info; \
	else \
		echo "Установите lcov (sudo apt-get install lcov)"; \
	fi

# Очистка
clean:
	rm -rf $(OBJ_DIR) *.gcno *.gcda *.gcov *.info gcov_report
	rm -f $(LIB_NAME)

help:
	@echo "Доступные цели:"
	@echo "  make                - сборка библиотеки"
	@echo "  make test           - запуск базовых тестов"
	@echo "  make test_comprehensive - запуск расширенных тестов"
	@echo "  make test_all       - запуск всех тестов"
	@echo "  make gcov_report    - отчёт покрытия кода"
	@echo "  make clean          - очистка проекта"
	@echo "  make help           - показать справку"
