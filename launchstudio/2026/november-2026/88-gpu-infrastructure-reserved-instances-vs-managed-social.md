CASE FILE: Reserved GPUs running at 28%

SUBJECT: Marcus Ohene, founder of Transcriptly, an AI meeting-transcription platform built with Bolt on a fine-tuned Whisper model.

DECISION: As usage passed 40,000 minutes a day, he committed to a one-year reserved GPU package to escape rising per-minute API transcription costs.

SYMPTOMS (three months in):
- The cloud bill dropped as expected.
- Peak-hour transcription latency got worse, not better.
- His home-made dashboard showed GPU utilisation around 28% most of the day.

DIAGNOSIS:
- The serving layer wasn't batching requests efficiently.
- Autoscaling was reactive, not predictive, so capacity lagged demand exactly when users needed it most.

REMEDY (LaunchStudio, without changing the reserved capacity commitment, €4,200, Relaunch & Scale Package, 11 business days):
- The serving stack reconfigured with proper request batching and dynamic quantisation.
- Predictive scaling calibrated to Transcriptly's actual daily traffic curve.
- Real monitoring, with alerts on utilisation and latency thresholds.
- The transcription interface untouched.

OUTCOME:
- Peak-hour GPU utilisation up to 74%.
- Peak-time latency cut by more than half.
- The reserved capacity now delivers the savings it was bought for.

Is the infrastructure you've paid for actually busy when your users are?

https://launchstudio.eu/en/blog/gpu-infrastructure-reserved-instances-vs-managed

#LaunchStudio #Manifera #AISaaS #GPUInfrastructure #AIInference
