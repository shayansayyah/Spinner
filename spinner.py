import threading
from typing import List, Optional, Union

class Spinner:
    def __init__(self, frames : Optional[Union[str , List[str]]] = None , message : Optional[str] = None , delay = 0.25):
        FRAMES = {
            "classic" : ["|","/","-","\\"],
            "ball" : ["(●    )", "( ●   )", "(  ●  )", "(   ● )", "(    ●)", "(   ● )", "(  ●  )", "( ●   )"],
            "arrow" : ["↑", "→", "↓", "←"],
            "braille" : ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"],
            "bar": ["[    ]", "[=   ]", "[==  ]", "[=== ]", "[====]", "[ ===]", "[  ==]", "[   =]"]
        }

        if not message:
            message = "Loading"

        if not isinstance(frames,(str, type(None), list)):
            raise TypeError("frames must be list or str")

        elif isinstance(frames, (str, type(None))):
            frames = FRAMES.get(frames, FRAMES["bar"])

        self.frames = frames
        self.message = message
        
        self.delay = delay
        self.index = 0
        self.thread = None
        self._error = None
        self._stop_event = threading.Event()

    def start(self):
        if self.thread and self.thread.is_alive():
            return
        self._stop_event.clear()
        self.index = 0
        self.thread = threading.Thread(target=self.animate, daemon=True)
        self.thread.start()
        
    def animate(self):
        try:
            while not self._stop_event.is_set():
                self.draw()
                self.next_frame()
                self._stop_event.wait(self.delay)
        except Exception as exc:
            
            self._error = exc

    def stop(self, message: Optional[str] = "Done"):
        if self._error:
            raise RuntimeError("Spinner thread failed") from self._error

        self._stop_event.set()
        if self.thread:
            self.thread.join()

        self.message = message
        print(f"\r\033[K{self.message}", flush=True)

    def draw(self):
        frame = self.frames[self.index]
        print(f"\r\033[K{frame} {self.message}", end='', flush=True)

    def next_frame(self):
        self.index = (self.index + 1) % len(self.frames)
