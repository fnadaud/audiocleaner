from dataclasses import dataclass

import numpy as np


@dataclass(slots=True)
class AudioBuffer:
    samples: np.ndarray
    sample_rate: int

    @property
    def duration(self) -> float:
        return len(self.samples) / self.sample_rate

    @property
    def channels(self) -> int:
        if self.samples.ndim == 1:
            return 1

        return self.samples.shape[1]