# [0.1.1] - 2024-10-18

## Added

- Mail Settings for mail report at the workflow completion
- 2D Cor 2T workflow (in Optional Series)
- Unbetted series saved into workflow results
- New dependency checks in Home

## Changed

- Various python packages dependency requirement updated
- FSL robustfov for neck cropping
- 3D Slicer **setMasterVolumeNode** replaced with **setSourceVolumeNode**
- pydicom **read_file** replaced with **dcmread**
- ASL Flirt cost function param **Mutual Information** replaced with **Normalized Mutual Information**

## Fixed

- SWANe compatibility with FSL ver. >= 7.0.0
- fMRI Task B name setting field unlocked for rArB block design
- Various typos