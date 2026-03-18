CC=gcc
CFLAGS=-Iinclude

LIBSRC=src/cpu_stats.c src/memory_stats.c src/load_stats.c src/stats_collector.c
APPSRC=app/monitor.c

all:
	$(CC) $(CFLAGS) $(LIBSRC) $(APPSRC) -o monitor

clean:
	rm -f monitor
