CC = gcc CFLAGS = -Wall - Wextra - Werror - std = c11 AR = ar rcs RM =
                      rm - f

#Исходники библиотеки
                               NAME = s21_string.a SRCS =
                          s21_another_string.c s21_sprintf.c s21_sscanf.c OBJS =
                              $(SRCS :.c =.o)

#Исходники тестов
                                  TEST = test TEST_SRCS =
                                      tests / test.c #!!!!!!!!!!!!!!TEST_OBJS =
                                          $(TEST_SRCS :.c =.o)

#Папки для отчёта
                                              REPORT_DIR =
                                                  report

#Цели
                                                      all : $(NAME) test

                                                            $(NAME)
    : $(OBJS) $(AR) $ @$ ^

      %.o : %.c s21_string.h $(CC) $(CFLAGS) - c $ <
          -o $ @

              test : $(NAME) $(TEST_OBJS) $(CC) $(CFLAGS) $(TEST_OBJS) $(NAME) -
              o $(TEST) - lcheck - lm - lpthread -
              lrt

                  gcov_report : CFLAGS +=
    -fprofile - arcs - ftest -
    coverage gcov_report : clean $(TEST)./ $(TEST) lcov - t "gcov_report" -
    o coverage.info - c - d.genhtml coverage.info -
    o $(REPORT_DIR) @echo "HTML report generated at $(REPORT_DIR)/index.html"

        clean : $(RM) $(OBJS) $(TEST_OBJS) $(NAME) $(TEST) $(RM) *
                    .gcno *.gcda *.gcov coverage.info $(RM) -
    r $(REPORT_DIR)

        re : clean all
