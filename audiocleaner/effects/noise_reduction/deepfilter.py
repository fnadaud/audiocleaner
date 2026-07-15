import torch

from audiocleaner.audio import AudioBuffer
from audiocleaner.effects.base import AudioEffect
from audiocleaner.effects.registry import register_effect


@register_effect("noise_reduction")
class DeepFilterNoiseReduction(AudioEffect):
    """
    Noise reduction using DeepFilterNet.
    """

    def apply(
        self,
        audio: AudioBuffer,
    ) -> AudioBuffer:

        from df.enhance import enhance, init_df

        model, df_state, _ = init_df()

        samples = torch.from_numpy(
            audio.samples
        ).float()

        # DeepFilterNet expects (batch, samples)
        if samples.ndim == 1:
            samples = samples.unsqueeze(0)

        enhanced = enhance(
            model,
            df_state,
            samples,
        )

        # Convert torch tensor back to numpy
        if isinstance(enhanced, torch.Tensor):
            enhanced = enhanced.cpu().numpy()

        # Back to AudioBuffer format: (samples,)
        if enhanced.ndim == 2:
            enhanced = enhanced.squeeze(0)

        return AudioBuffer(
            samples=enhanced,
            sample_rate=audio.sample_rate,
        )