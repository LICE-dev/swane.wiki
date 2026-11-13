# [0.3] - 2026-11-13

## Added

- **Experimental native Windows support**: SWANe can be installed on Windows 10/11 with pip and run with the processing engines that do not need FSL and FreeSurfer (see [[SWANe on Windows|05-SWANe-on-Windows]]).
- **SWANe installer** for Ubuntu and macOS: a single command creates a dedicated conda environment (`swane-env`) with Python 3.12 and SWANe, optionally installs a minimal FSL, installs the Ubuntu system packages and adds a `swane` launcher. The `--install-dir` option places the environments in a folder of your choice. It is now the recommended installation method (see [[Getting Started|03-Getting-Started#quick-install-ubuntumacos]]).
- **Processing engines**: the former *Synth Tools* section of the Application Settings is now called **Processing engines** and lets the user choose the tool used for each processing step:
  - **Brain extraction engine**: ANTs (antspynet, default), FSL BET or FreeSurfer SynthStrip;
  - **Registration engine**: ANTs (antspyx, default), FSL (FLIRT/FNIRT) or FreeSurfer SynthMorph;
  - **Tractography engine**: dipy (CSD + RecoBundles, default) or FSL (XTRACT/probtrackx2);
  - **Segmentation engine**: ANTs (antspyx Atropos, default) or FSL (FAST);
  - **Task fMRI engine**: Python (nilearn/scikit-learn, default) or FSL (FEAT).
- **ANTs registration**: linear and nonlinear registrations run by default with ANTs (antspyx), for every workflow.
- **antspynet brain extraction** as an alternative to FSL BET, with a new *antspynet brain-extraction threshold* workflow preference.
- **dipy tractography engine**: constrained spherical deconvolution, probabilistic tracking and bundle recognition with RecoBundles and the HCP842 bundle atlas. New DTI preferences: *Cingulum*, *Seed density for tractography*, *Maximum tracking angle*, *Tracking step size*. Results are exported as streamline bundles; bundles poorly matched to the atlas are flagged as **(LOW CONFIDENCE)** in 3D Slicer.
- **ANTs Atropos tissue segmentation** as an alternative to FSL FAST. The tissue segmentation is computed once on the 3D T1w and shared by the analyses that need it.
- **Python task fMRI engine** (nilearn/scikit-learn) as an alternative to FSL FEAT.
- **FreeSurfer analysis step** workflow preference: *Disabled*, *SynthSeg Cortical Parcellation only*, *Surfaces + Cortical Parcellation*, *Complete Recon-all*.
- **SynthSeg fast mode** workflow preference.
- **Limit Synth tools CPU cores** application setting.
- **Estimated RAM allocation per subject** and **Enable resource monitor** application settings.
- **Third-party license consent**: at the first launch, and whenever the version of a detected tool changes, SWANe shows the licenses of the external tools (FSL, FreeSurfer, 3D Slicer, dcm2niix, antspyx, antspynet, dipy) and requires their acceptance.
- **Home tab**: each detected dependency shows a link to its license, and a new **Atlases** column lists the atlases and templates used by SWANe with their licenses.
- **Resting State fMRI**: the independent component time courses are saved as `ica_mix` and shown in 3D Slicer next to the component maps.
- **Kurtosis** venous volume detection mode for Venous MRA, now the default.
- Progress messages while the processing modules load and while templates, antspynet models and the dipy atlas are downloaded at workflow generation.
- SWANe icon in the Linux taskbar/dock and Linux desktop entry.
- Link to the FreeSurfer recon-all log in the subject log folder.
- Venous CT: the non-contrast CT registered to the T1w reference (`r-ct_noncontrast`) is saved in the results and shown in 3D Slicer.

## Changed

- **Python requirement**: from >=3.10 to >=3.12.
- **FSL requirement**: from >=6.0.6 to >=6.0.7.8.
- **FSL** is now a **recommended** dependency: SWANe runs all the analyses except the Resting State fMRI with the new default processing engines, which do not need FSL. The FSL engines can still be selected when FSL is installed; a stored FSL engine choice falls back to the default if FSL is not detected.
- **New default processing engines**: ANTs (antspynet) for brain extraction, dipy (CSD + RecoBundles) for tractography, ANTs (antspyx Atropos) for tissue segmentation and Python (nilearn/scikit-learn) for task fMRI. Registration still runs with ANTs (antspyx).
- **Resting State fMRI** requires FSL: without FSL the Resting State fMRI optional series cannot be enabled.
- **dcm2niix** and **niimath** are now installed automatically as Python packages together with SWANe: a separate dcm2niix installation is no longer needed.
- Image maths steps now run with niimath instead of fslmaths.
- **Nipype** updated to 1.12; other Python package requirements updated (see [[Getting Started|03-Getting-Started#python-packages]]).
- The MNI and symmetric atlases are now downloaded from TemplateFlow at the first workflow generation; the `swane_supplement` package is no longer needed.
- Bias field correction of the reference image with ANTs N4.
- **Configuration Wizard** redesigned: the user chooses the share of the computer SWANe can use (Light, Balanced, High) and how many subjects can be analysed at the same time, then the processing engines, the GPU acceleration and the FreeSurfer outputs.
- All the subject tabs together cannot use more than 90% of the RAM; the number of parallel subjects is also limited by the CPU cores.
- ANTs registration RAM requirement lowered to 4 GB.
- **Resting State fMRI** always runs on FSL MELODIC. The *Melodic dimensionality* preference is renamed **Independent Components to estimate** (existing configurations are migrated automatically).
- **Resting State fMRI with ICA-AROMA**: decomposition and denoising use the data before the temporal high-pass filter, which is applied after denoising.
- Venous CT and Stereo-EEG CT registrations follow the selected registration engine.
- *FLIRT between modalities cost function* (ASL/PET) is used only with the FSL registration engine.
- Preferences that cannot be used with the selected engines are hidden or disabled, with a tooltip explaining why.
- Faster startup: dependency checks and processing modules are loaded in background.
- The 3D Slicer installation is checked again at every startup.
- The Resting State fMRI independent component decomposition (MELODIC) is seeded, so it is reproducible.
- The installer asks which conda and environments directory to use.

## Removed

- *CPU management for multicore steps* and *Exclude FreeSurfer Synth tools* application settings, replaced by the processing engine choices and the *Limit Synth tools CPU cores* setting.
- fsaverage atlas references.

## Fixed

- DTI: the b-vectors rotated by FSL `eddy` are now used by `dtifit` and `bedpostx`. Re-processing a subject will not reproduce the results of previous versions.
- Changing the DTI CPU allocation no longer invalidates the cached Eddy results.
- ASL/PET surface sampling no longer starts before recon-all completes.
- Resting state model order estimation.
- IC time course viewer with a single independent component.
- Occasional 3D Slicer process hang.
- Preference wizard window placement and FreeSurfer Synth checkbox availability on low-RAM computers.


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