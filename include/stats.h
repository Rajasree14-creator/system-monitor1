#ifndef STATS_H
#define STATS_H

double get_cpu_usage();
double get_memory_usage();
double get_load_average();

void collect_and_log_stats(const char *filename);

#endif
