# safe_lock.py
import curses
import time

PASSWORD_BENAR = "12345"

def main(stdscr):
    curses.curs_set(0)  # sembunyikan cursor
    stdscr.nodelay(False)
    
    while True:
        stdscr.clear()
        stdscr.addstr(2, 5, "=== SIMULASI LOCK TERMUX ===", curses.A_BOLD)
        stdscr.addstr(4, 5, "Masukkan password untuk unlock aplikasi.", curses.A_DIM)
        stdscr.addstr(6, 5, "Password: ")
        stdscr.refresh()
        
        curses.echo()
        pw = stdscr.getstr(6, 15, 20).decode('utf-8')
        curses.noecho()
        
        if pw == PASSWORD_BENAR:
            # animasi loading
            for i in range(5):
                stdscr.clear()
                stdscr.addstr(4, 5, f"✅ Password benar! Membuka akses{'.'*i}")
                stdscr.refresh()
                time.sleep(0.5)
            stdscr.addstr(6, 5, "Tekan apapun untuk keluar...")
            stdscr.getch()
            break
        else:
            stdscr.clear()
            stdscr.addstr(4, 5, "❌ Password salah!", curses.color_pair(1))
            stdscr.addstr(6, 5, "Coba lagi...")
            curses.beep()
            stdscr.refresh()
            time.sleep(1.5)

# inisialisasi warna
curses.initscr()
curses.start_color()
curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)
curses.wrapper(main)
