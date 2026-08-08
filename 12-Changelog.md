# [0.2.1.1] - 2026-08-08

## Hotfix

- Added a `filelock` version constraint to avoid a multiprocessing issue with Nipype 1.10.0.

## Changed

- Minor layout improvements in `ToolReferenceWindow`.


# [0.2.1] - 2026-07-20

## Changed

- Improved linear and nonlinear registration output handling by explicitly applying the computed transforms to unstripped images
- DTI preprocessing registration now uses the brain-extracted reference image
- Improved the readability of DICOM series labels and automatic series-association prompts
- Updated `dicom-sequence-classifier` from `1.0.4` to `1.0.5`

## Fixed

- False multiple-instance detection by validating process creation time in addition to PID
- FLIRT registration now searches both negative and positive x-axis ranges
- N4 bias correction now handles minimal geometric differences between input-image and mask origins while rejecting larger mismatches


# [0.2] - 2026-03-14

## Added

- **Venous CT Workflow**
- **Stereo-EEG CT Workflow**
- **Resting State fMRI Workflow**
- information window for running and completed workflow steps
- FreeSurfer Synth tools support
- introduced a configuration wizard for easier initial configuration

## Changed

- **Venous MRA** and **Task fMRI** now flagged as optional analyses
- Recon-all can now be run partially, allowing users to execute only the steps they need
- Recon-all core management improved
- Preferences window layout improved

## Fixed

- Result tab now correctly refreshes the file list after workflow fresh execution.


# [0.1.5.2] - 2025-12-11

## Added

- **ImageType series error shown after DICOM folder scan**: the error is shown only if no valid series are found into the folder and list all the wrong ImageType found in the path
- **Shutdown SWANe at Analysis End**: in Toolbar --> Tools, if enabled it turns off the OS when SWANe ends all the started analyses without error
- **UBUNTU ONLY**: check xclip dependency existance.

## Changed

- multiframe series reading improved
- networkx version requisites
- nipype version requisites
- using typing package to ensure SWANe compatibility with older python versions
- DICON scan improved

## Fixed

- Minor bug in subject workflow status tracing.


# [0.1.5.1] - 2025-12-04

## Changed

- **Python requirement**: from >=3.7 to >=3.10.
- **nibabel requirement**: from <=5.3.0 to >=5.3.0,<6.
- **fMRI Delete Start Volumes preference**: from range[1,500] to range[0,500].


# [0.1.5] - 2025-11-22

## Added

- **ImageType series error shown after DICOM folder scan**: the error is shown only if no valid series are found into the folder and list all the wrong ImageType found in the path
- **Shutdown SWANe at Analysis End**: in Toolbar --> Tools, if enabled it turns off the OS when SWANe ends all the started analyses without error
- **UBUNTU ONLY**: check xclip dependency existance.

## Changed

- multiframe series reading improved
- networkx version requisites
- nipype version requisites
- using typing package to ensure SWANe compatibility with older python versions

## Fixed

- Minor bug in subject workflow status tracing.

# [0.1.4] - 2025-02-18

## Added

- setuptools dependency for GPUtils Series
- fMRI cluster outputs with different thresholds (3.1, 5.1, 7.1)
- Threshold for 3DSlicer DTI Tract in Workflow Preferences
- Threshold (%) for 3DSlicer Vein Segment in Workflow Preferences
- Cost Function for ASL/PET in Workflow Preferences

## Changed

- PySide6 QSpinBox & QDoubleSpinBox implementation in App & Workflow Preferences

# [0.1.3] - 2024-11-28

## Fixed

- PySide6 ThreadPool handing bug on python3.10

# [0.1.2] - 2024-11-25

## Added

- Multiframe Series reading function

## Changed

- FLAT1 Outliers Mask restored
- DICOM Tree analyze worker improved

## Fixed

- fMRI Task names conflict in nypipe command
- numpy >= 2 conflict with nypipe: numpy version forced to < 2 waiting for nypipe upgrade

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