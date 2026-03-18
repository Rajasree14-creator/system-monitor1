#include <stdio.h>
#include <time.h>
#include "../include/stats.h"

static void write_stats(FILE *fp, double cpu, double mem, double load) {
    time_t now = time(NULL);
    fprintf(fp, "%ld : %.2f : %.2f : %.2f\n", now, cpu, mem, load);
    fflush(fp);
}

void collect_and_log_stats(const char *filename) {

    FILE *fp = fopen(filename, "a");
    if (!fp) return;

    double cpu = get_cpu_usage();
    double mem = get_memory_usage();
    double load = get_load_average();

    write_stats(fp, cpu, mem, load);

    fclose(fp);
}
