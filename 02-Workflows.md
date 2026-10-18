**SWANe** consists in a number of parallel workflows.<br />
Each one of these workflows is enabled if the user loads the relative Series in the **[[Data Load subtab|01-The-User-Interface#data-load-subtab]]**.<br />
Some of these analyses are optional or can be customized.
In the following paragraphs this guide specifies which preferences are related to each workflow.
The user sets these preferences in the **Workflow preferences window**.

> [!WARNING]
Some analyses could take some time, especially on old computers.<br />
In the next paragraphs a rough estimation of the computation time will be given for each analysis.<br />
The estimation is based on an Intel i5 8th Gen. 6-core CPU with 8 GB RAM.

Due to the complexity of configuring analyses preferences and the potential long computation time, **SWANe** provides two convenient workflow preference presets:

- The **Morpho-Functional** preset is intended as an instrument to better characterize the Epileptogenic Zone (EZ) and enables, if possible:
  - hippocampal and amygdala segmentation based on FreeSurfer analysis;
  - FlaT1 analysis;
  - Asymmetry index map for PET and ASL.
- The **Structural** preset aims to build up the multimodal 3D scene of all imaging modalities merged in subject individual space. The above time-consuming analyses are disabled, while probabilistic tractography is enabled.

The two presets are not rigidly independent, but each of them might be personalized with additional analyses.

***

# Processing engines

Some processing steps can be performed with different tools, chosen in the **Processing engines** section of the **[[Application Settings|01-The-User-Interface#processing-engines]]** or in the **[[Configuration Wizard|01-The-User-Interface#configuration-wizard]]**. The selected engines are used by all the workflows:

| **Step** | **Default engine** | **Alternative engines** |
| --- | --- | --- |
| Brain extraction (skull removal) | ANTs (antspynet) | FSL BET, FreeSurfer SynthStrip |
| Linear and nonlinear registration | ANTs (antspyx) | FSL (FLIRT/FNIRT), FreeSurfer SynthMorph |
| Tractography | dipy (CSD + RecoBundles) | FSL (XTRACT/probtrackx2) |
| Tissue segmentation | ANTs (antspyx Atropos) | FSL (FAST) |
| Task fMRI | Python (nilearn/scikit-learn) | FSL (FEAT) |

> [!NOTE]
The default engines do not need FSL; the FSL engines can be selected only if FSL is installed. The steps described below are common to all the engines, unless otherwise specified. Some workflow preferences are used only by a specific engine: when another engine is selected, they are hidden in the **Workflow preferences window**.

The templates and atlases used by the workflows (MNI152 templates from TemplateFlow, FLAT1 reference maps, HCP842 bundle atlas) are listed in the **Atlases** column of the **[[Home tab|01-The-User-Interface#home]]**.

Below a summary chart for each of **SWANe** analyses.

***

# 3D T1w analysis
Generates T13D Nifti files to use as reference.

**Estimated analysis time: approx. 5 minutes.**

```mermaid
flowchart TD
data("<h3><b>Required Data</b></h3>
3D T1w")
steps("<h3><b>Main Steps</b></h3>
DICOM ⮕ Nifti Conversion
Reorientation to standard orientation
Neck removal and field of view cropping
Scalp removal
Bias field correction (ANTs N4)
<b>IF REQUIRED</b> Tissue segmentation (white matter, grey matter, CSF)")
results("<h3><b>Results</b></h3>
<b>ref.nii.gz</b>: T13D Nifti file
<b>ref_brain.nii.gz</b>: skull stripped T13D Nifti file")

data-->steps
steps-->results

style data fill:#AED6F1,stroke:#5499C7,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

> [!NOTE]
The tissue segmentation is computed only once and only if an analysis needs it (FlaT1 analysis or dipy tractography).

### 3D T1w, FreeSurfer and FlaT1 Preferences
- **Bias reduction for skull removal** enables the [-B argument](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/BET/UserGuide#Variations_on_default_bet2_functionality_.28mutually_exclusive_options.29) for BET (FSL BET engine only).
- **Threshold value for skull removal** sets the threshold value of [-f argument](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/BET/FAQ#What_do_the_-f_and_-g_options_in_BET_do.3F) for BET (FSL BET engine only).
- **antspynet brain-extraction threshold** sets the probability threshold (0 to 1) for the antspynet brain mask (antspynet engine only).
- **FLAT1 analysis** enables the corresponding [[FlaT1 analysis|02-Workflows#flat1-analysis]] (requires 3D Flair).
- **FreeSurfer analysis step** enables the [[FreeSurfer analysis|02-Workflows#freesurfer-analysis]] and chooses its extent:
  - **Disabled**;
  - **SynthSeg Cortical Parcellation only** (requires FreeSurfer 8.1.0 and enough RAM);
  - **Surfaces + Cortical Parcellation**;
  - **Complete Recon-all**.
- **FreeSurfer hippocampal and amygdala subfields** enables the corresponding segmentation into the FreeSurfer analysis (requires FreeSurfer surfaces and the Matlab Runtime).
- **Use SynthSeg fast mode** makes SynthSeg faster and less RAM-demanding, but less accurate.

![3D T1w](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/workflow-preferences-3d-t1w.png)

***

# 3D Flair analysis

Generates 3D Flair Nifti files and perform linear registration to reference space.

**Estimated analysis time: approx. 15 minutes.**

```mermaid
flowchart TD
data("<h3><b>Required Data</b></h3>
3D Flair")
analysis("<h3><b>Required Analysis</b></h3>
3D T1w")
steps("<h3><b>Main Steps</b></h3>
DICOM ⮕ Nifti Conversion
Neck and scalp Removal
Bias field correction
Linear registration to reference space")
results("<h3><b>Results</b></h3>
<b>r-flair.nii.gz</b>: 3D Flair Nifti file
<b>r-flair_brain.nii.gz</b>: skull stripped 3D Flair Nifti file")

data-->steps
analysis-->steps
steps-->results

style data fill:#AED6F1,stroke:#5499C7,stroke-width:3px,color:black
style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

### 3D Flair and Post Contrast 3DT1w Preferences
- **Bias reduction for skull removal** enables the [-B argument](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/BET/UserGuide#Variations_on_default_bet2_functionality_.28mutually_exclusive_options.29) for BET (FSL BET engine only).
- **Threshold value for skull removal** sets the threshold value of [-f argument](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/BET/FAQ#What_do_the_-f_and_-g_options_in_BET_do.3F) for BET (FSL BET engine only).
- **antspynet brain-extraction threshold** sets the probability threshold for the antspynet brain mask (antspynet engine only).

![Workflow - 3D Flair](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/workflow-preferences-3d-flair.png)

***

# 2D Cor/Sag/Tra Flair analysis

Generates 2D Flair Nifti files and perform linear registration to reference space.

**Estimated analysis time: approx. 15 minutes.**

```mermaid
flowchart TD
data("<h3><b>Required Data</b></h3>
2D Flair")
analysis("<h3><b>Required Analysis</b></h3>
3D T1w")
preferences("<h3><b>2D Flair Preferences</b></h3>
<b>Coronal</b> OR <b>Sagittal</b> OR <b>Trasverse</b>")
steps("<h3><b>Main Steps</b></h3>
DICOM ⮕ Nifti Conversion
Neck and scalp Removal
Linear registration to reference space")
results("<h3><b>Results</b></h3>
<b>r-flair2d_coronal/sagittal/transverse.nii.gz</b>: 2d Flair Nifti file
<b>r-flair2d_coronal/sagittal/transverse_brain.nii.gz</b>: skull stripped 2d Flair Nifti file")

data-->steps
analysis-->steps
preferences-->steps
steps-->results

style data fill:#AED6F1,stroke:#5499C7,stroke-width:3px,color:black
style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px,color:black
style preferences fill:#D2B4DE,stroke:#8E44AD,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

***

# 2D Cor T2 analysis

Generates 2D Cor T2 Nifti files and perform linear registration to reference space.

**Estimated analysis time: approx. 5 minutes.**

```mermaid
flowchart TD
data("<h3><b>Required Data</b></h3>
2D T2 coronal")
analysis("<h3><b>Required Analysis</b></h3>
3D T1w")
steps("<h3><b>Main Steps</b></h3>
DICOM ⮕ Nifti Conversion
Neck and scalp Removal
Linear registration to reference space")
results("<h3><b>Results</b></h3>
<b>r-t2_cor.nii.gz</b>: 2d Cor T2 Nifti file
<b>r-t2_cor_brain.nii.gz</b>: skull stripped 2d T2 Nifti file")

data-->steps
analysis-->steps
steps-->results

style data fill:#AED6F1,stroke:#5499C7,stroke-width:3px,color:black
style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

***

# Post-contrast 3D T1w analysis

Generates post-contrast 3D T1w NIFTI files and perform linear registration to T13D reference space.

**Estimated analysis time: approx. 15 minutes.**

```mermaid
flowchart TD
data("<h3><b>Required Data</b></h3>
Post-Contrast 3D T1w")
analysis("<h3><b>Required Analysis</b></h3>
3D T1w")
steps("<h3><b>Main Steps</b></h3>
DICOM ⮕ Nifti Conversion
Neck and scalp Removal
Bias field correction
Linear registration to reference space")
results("<h3><b>Results</b></h3>
<b>r-mdc.nii.gz</b>: Post-Contrast 3D T1w Nifti file
<b>r-mdc_brain.nii.gz</b>: skull stripped Post-Contrast 3D T1w Nifti file
")

data-->steps
analysis-->steps
steps-->results

style data fill:#AED6F1,stroke:#5499C7,stroke-width:3px,color:black
style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

***

# FreeSurfer analysis

Performs FreeSurfer[3] cortical reconstruction and, if enabled, segmentation of the hippocampal substructures and the nuclei of the amygdala.

The extent of the analysis is set by the **FreeSurfer analysis step** preference:
- **SynthSeg Cortical Parcellation only**: fast deep-learning cortical parcellation with SynthSeg, without surfaces (requires FreeSurfer 8.1.0);
- **Surfaces + Cortical Parcellation**: the recon-all steps needed to obtain the cortical surfaces and parcellation;
- **Complete Recon-all**: the complete recon-all cortical reconstruction process.

**Estimated analysis time: approx. 10 hours for the complete recon-all, much less for the partial steps and SynthSeg.**

```mermaid
flowchart TD
analysis("<h3><b>Required Analysis</b></h3>
3D T1w")
freesurferpreferences("<h3><b>FreeSurfer Analysis Step Preferences</b></h3>
Chooses the FreeSurfer analysis extent")
hippocampalpreferences("<h3><b>FreeSurfer Hippocampal Subfield Preferences</b></h3>
Enables the <b>segmentation of the hippocampal</b>
Enables the <b>amygdala substructures</b>")
steps("<h3><b>Main Steps</b></h3>
Recon-all cortical reconstruction process (complete or partial) OR SynthSeg cortical parcellation
Linear transformation of cortical segmentation in reference 
space
White matter and basal ganglia/thalami (BGT) extraction
<b>OPTIONAL</b> Hippocampal and amygdala segmentation")
results("<h3><b>Results</b></h3>
<b>r-aparc_aseg.mgz</b>: aparc parcellation in T13D reference space
<h4><b>With surfaces</b></h4>
<b>rh.pial</b>: right hemisphere pial surface
<b>lh.pial</b>: left hemisphere pial surface
<b>rh.white</b>: right hemisphere white matter surface
<b>lh.white</b>: left hemisphere white matter surface
<h4><b>With hippocampal subfields</b></h4>
<b>segmentHA/rh.hippoAmygLabels.mgz</b>: right side labels from 
segmentation of the hippocampal and amygdala substructures
<b>segmentHA/lh.hippoAmygLabels.mgz</b>: left side labels from segmentation 
of the hippocampal and amygdala substructures")

analysis-->steps
freesurferpreferences-->steps
hippocampalpreferences-->steps
steps-->results

style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px,color:black
style freesurferpreferences fill:#D2B4DE,stroke:#8E44AD,stroke-width:3px,color:black
style hippocampalpreferences fill:#D2B4DE,stroke:#8E44AD,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

> [!TIP]
If the **Use Synth tools during recon-all** application setting is enabled (FreeSurfer 8.1.0 and enough RAM required), recon-all uses the FreeSurfer Synth tools to reduce the analysis time.

***

# FlaT1 analysis

Creates a junction[5,6] and extension[7] z-score map based on 3D T1w, 3D Flair and a mean template.

**Estimated analysis time: approx. 1 hour.**

```mermaid
flowchart TD
analysis("<h3><b>Required Analysis</b></h3>
3D T1w
3D Flair")
steps("<h3><b>Main Steps</b></h3>
Nonlinear registration to MNI atlas
Segmentation of white matter, grey matter, CFS (shared with the 3D T1w analysis)
Flair/T1 normalization (binary flair)
Outliers and cerebellum removal
External percentiles removal for gray white matter and gray 
matter distribution
Junction and z-score map calculation
Brain/cerebellum grey matter normalization
Extension and z-score map calculation")
results("<h3><b>Results</b></h3>
<b>r-extension_z.nii.gz</b>: extension z-score map in reference space
<b>r-junction_z.nii.gz</b>: junction z-score map in reference space
<b>r-binary_flair.nii.gz</b>: binary flair in reference space")

analysis-->steps
steps-->results

style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

***

# PET & Arterial Spin Labeling (ASL) analysis

Analysis for:

- Registration to reference;
- Z-score and asymmetry index maps;
- Projection on FreeSurfer pial surface.

**Estimated analysis time: approx. 10 hours (including the FreeSurfer analysis required for the surface projection).**

```mermaid
flowchart TD
data("<h3><b>Required Data</b></h3>
PET or ASL")
analysis("<h3><b>Required Analysis</b></h3>
3D T1w
<b>OPTIONAL</b> FreeSurfer")
preferences("<h3><b>Asymmetry Index Map for ASL & PET Preferences</b></h3>
Enables the asymmetry index calculation")
steps("<h3><b>Main Steps</b></h3>
DICOM ⮕ Nifti Conversion
Linear registration to reference space
Brain mask for Scalp removal
Smoothing

<h4><b>With Asymmetry Index preference enabled</b></h4>
Nonlinear registration to symmetric atlas (MNI152NLin2009cSym)
Asymmetry index calculation

<h4><b>With FreeSurfer analysis avaiable</b></h4>
Intensity normalization compared to basal ganglia
Maps projection on RH/LH pial surface (requires FreeSurfer surfaces)")
results("<h3><b>Results</b></h3>
<b>r-pet/asl.nii.gz</b>: functional map in reference space

<h4><b>With Asymmetry Index</b></h4>
<b>r-pet/asl_ai.nii.gz</b>: asymmetry index in reference space
<b>pet/asl_ai_surf_rh/lh.mgz</b>: asymmetry index projection on RH/LH pial surface

<h4><b>With FreeSurfer</b></h4>
<b>r-pet/asl_zscore.nii.gz</b>: z-score statistics compared to BGT
<b>pet/asl_surf_rh/lh.mgz</b>: map projection on RH/LH pial 
surface
<b>pet/asl_zscore_surf_rh/lh.mgz</b>: z-score map projection on 
RH/LH pial surface")

data-->steps
analysis-->steps
preferences-->steps
steps-->results

style data fill:#AED6F1,stroke:#5499C7,stroke-width:3px,color:black
style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px,color:black
style preferences fill:#D2B4DE,stroke:#8E44AD,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

### PET and ASL Preferences
- **FLIRT between modalities cost function** sets the cost function of the registration to reference space (FSL registration engine only).
- **Asymmetry Index map for ASL/PET** enables the asymmetry index calculation for the analyses (requires time-consuming non-linear registration with a symmetric atlas).
- **Threshold for Asymmetry Index map outliers removal** sets the threshold value to detect and discard the outliers (100 for no thresholding, suggested 80-90).

![Workflow - ASL](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/workflow-preferences-asl.png)

***

# Diffusion Tensor Imaging preprocessing

DTI preprocessing workflow and fractional anisotropy calculation.

The workflow depends on the selected **Tractography engine**.

**Estimated analysis time: approx. 5 hours.**

### FSL (XTRACT/probtrackx2) engine (requires FSL)

```mermaid
flowchart TD
data("<h3><b>Required Data</b></h3>
Diffusion Tensor Imaging")
analysis("<h3><b>Required Analysis</b></h3>
3D T1w")
preferences("<h3><b>DTI Tractrography Preferences</b></h3>
Enables the Bayesian estimation of diffusion parameters")
steps("<h3><b>Main Steps</b></h3>
DICOM ⮕ Nifti Conversion
B0 extraction
Scalp removal
Eddy current and motion artifacts correction
DTI metrics calculation
Registration to reference space
<b>OPTIONAL</b> Bayesian estimation of diffusion parameters")
results("<h3><b>Results</b></h3>
<b>r-FA.nii.gz</b>: fractional anisotropy map in reference space")

data-->steps
analysis-->steps
preferences-->steps
steps-->results

style data fill:#AED6F1,stroke:#5499C7,stroke-width:3px,color:black
style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px,color:black
style preferences fill:#D2B4DE,stroke:#8E44AD,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

### dipy (CSD + RecoBundles) engine (default)

```mermaid
flowchart TD
data("<h3><b>Required Data</b></h3>
Diffusion Tensor Imaging")
analysis("<h3><b>Required Analysis</b></h3>
3D T1w")
preferences("<h3><b>DTI Tractrography Preferences</b></h3>
Enables the whole-brain tractography")
steps("<h3><b>Main Steps</b></h3>
DICOM ⮕ Nifti Conversion
B0 extraction and scalp removal
Brain cropping
Denoising (non-local means)
Bias field correction
Motion correction
Tensor fitting and DTI metrics calculation
Registration to reference space
<b>OPTIONAL</b> Constrained spherical deconvolution
<b>OPTIONAL</b> Whole-brain probabilistic tractography seeded in the white matter
<b>OPTIONAL</b> Tractogram registration to the HCP842 bundle atlas")
results("<h3><b>Results</b></h3>
<b>r-FA.nii.gz</b>: fractional anisotropy map in reference space
<b>dti/</b>: whole-brain tractogram files")

data-->steps
analysis-->steps
preferences-->steps
steps-->results

style data fill:#AED6F1,stroke:#5499C7,stroke-width:3px,color:black
style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px,color:black
style preferences fill:#D2B4DE,stroke:#8E44AD,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

> [!NOTE]
At the first workflow generation with the dipy tractography engine, **SWANe** downloads the HCP842 bundle atlas (about 650 MB). The dipy tractography engine requires at least 6 GB of RAM per subject.

### DTI and Tractography Preferences
- **Use older but faster fsl eddy_correct** enables the use of the deprecated tool eddy_correct instead of the newer [eddy](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/eddy) tool, which is slower but more accurate and supports parallelization and GPU computation (FSL engine only).
- **DTI tractography** enables time-consuming [[Tractography analysis|02-Workflows#tractography]] (the user should enable each tract of interest from the options below).
- **Threshold for 3DSlicer DTI Tract** is multiplied by the tract waytotal to compute the threshold of the 3D model in the 3D Slicer scene (FSL engine only).
- **Parallel processes for each side tractography** splits each tract reconstruction into a number of processes (FSL engine only, ignored if CUDA is enabled).
- **Seed density for tractography** sets how many seeds are placed in the white matter mask, per reference voxel volume (higher means more streamlines, dipy engine only).
- **Maximum tracking angle** sets the maximum angle between consecutive tracking steps (dipy engine only).
- **Tracking step size** sets the step size in mm of the probabilistic tracker (dipy engine only).
- **Tract list**: the tracts to reconstruct. Arcuate Fasciculus, Corticospinal Tract and Optic Radiation are enabled by default. The **Cingulum** is available only with the dipy engine, while the Acoustic Radiation, the cingulum subsections and the thalamic radiations are available only with the FSL engine.

![Workflow - DTI](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/workflow-preferences-dti.png)

***

# Tractography

Tractography execution for each chosen tract.

**Estimated analysis time: approx. 1 hour for each tract.**

### FSL (XTRACT/probtrackx2) engine (requires FSL)

Probabilistic tractography using the FSL XTRACT protocols.

```mermaid
flowchart TD
analysis("<h3><b>Required Analysis</b></h3>
3D T1w
DTI Preprocessing")
dtipreferences("<h3><b>DTI Tractography Preferences</b></h3>
Enables the Bayesian estimation of diffusion parameters")
tractographypreferences("<h3><b>Tractography Settings Preferences</b></h3>
Enables specific tract reconstractions")
steps("<h3><b>Main Steps</b></h3>
Nonlinear registration to xtract protocol atlas space
Nonlinear transformation of protocol ROIs in diffusion space
Parallelized tractography with random seeds
<b>IF REQUIRED BY PROTOCOL</b> Inverted parallelized tractography
Sum of tractographies results
Transformation of the results in reference space")
results("<h3><b>Results</b></h3>
<b>dti/r-tractname_rh/lh.nii.gz</b>: RH/LH connectivity distribution in reference space
<b>dti/r-tractname_rh/lh_waytotal</b>: text file containing a single number corresponding to the total number of generated tracts not rejected by inclusion/exclusion mask criteria for RH/LH side")

analysis-->steps
dtipreferences-->steps
tractographypreferences-->steps
steps-->results

style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px,color:black
style dtipreferences fill:#D2B4DE,stroke:#8E44AD,stroke-width:3px,color:black
style tractographypreferences fill:#D2B4DE,stroke:#8E44AD,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

### dipy (CSD + RecoBundles) engine (default)

Bundle recognition from the whole-brain tractogram using RecoBundles and the HCP842 bundle atlas.

```mermaid
flowchart TD
analysis("<h3><b>Required Analysis</b></h3>
3D T1w
DTI Preprocessing (with whole-brain tractography)")
tractographypreferences("<h3><b>Tractography Settings Preferences</b></h3>
Enables specific tract reconstractions")
steps("<h3><b>Main Steps</b></h3>
Bundle recognition with RecoBundles for each side
Bundle refinement and recovery of poorly matched bundles
Transformation of the bundle in reference space")
results("<h3><b>Results</b></h3>
<b>dti/r-tractname_rh/lh.vtp</b>: RH/LH streamline bundle in reference space
<b>dti/r-tractname_rh/lh.lowconf.json</b>: present only if the bundle is poorly matched to the atlas model")

analysis-->steps
tractographypreferences-->steps
steps-->results

style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px,color:black
style tractographypreferences fill:#D2B4DE,stroke:#8E44AD,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

> [!NOTE]
The Fornix is reconstructed as a single bilateral bundle. Bundles poorly matched to the atlas are not hidden, but labelled as **(LOW CONFIDENCE)** in the 3D Slicer scene.

***

# Task fMRI analysis

fMRI first level analysis for a single or double task with constant task-rest paradigm.

Up to three different fMRI runs can be loaded and analyzed with different parameters.

The analysis is performed with the selected **Task fMRI engine**: Python (nilearn/scikit-learn, default) or FSL FEAT (requires FSL).

**Estimated analysis time: approx. 30 minutes.**

```mermaid
flowchart TD
data("<h3><b>Required Data</b></h3>
Task fMRI 1/2/3")
analysis("<h3><b>Required Analysis</b></h3>
3D T1w")
steps("<h3><b>Main Steps</b></h3>
DICOM ⮕ Nifti Conversion
Reference volume selection
Scalp removal
Linear registration to reference space
Start/End volumes removal
Image correction (motion and slice timing correction, outlier removal)
Smoothing
Intensity normalization
Highpass temporal filtering
Design specific file generation
General linear model estimation
Cluster extraction")
results("<h3><b>Results</b></h3>
<h4><b>For rArA design</b></h4>
<b>fMRI/r-fMRI_%_cluster_t%_TaskA_versus_Rest.nii.gz</b>: cluster of activation (task vs rest) in reference space for different threshold (3.1, 5.1, 7.1)

<h4><b>For rArBrArB design</b></h4>
<b>fMRI/r-fMRI_%_cluster_t%_TaskA_versus_TaskB.nii.gz</b>: cluster of activation (task A vs task B) in reference space for different threshold (3.1, 5.1, 7.1)
<b>fMRI/r-fMRI_%_cluster_t%_TaskB_versus_TaskA.nii.gz</b>: cluster of activation (task B vs task A) in reference space for different threshold (3.1, 5.1, 7.1)")

data-->steps
analysis-->steps
steps-->results

style data fill:#AED6F1,stroke:#5499C7,stroke-width:3px,color:black
style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

### Task fMRI Preferences
- **Task names** sets a label for the Task A and B (Task B requires rArB block design).
- **Block design** sets the event design between rArA (rest-taskA-rest-taskA...) and rArBrArB (rest-taskA-rest-taskB...).

>[!IMPORTANT]
All events and rests must have a constant duration.

- **Tasks duration (sec)** sets the duration of all task events.
- **Rest duration (sec)** sets the duration of all rests (can be set to 0 if the design does not include rest between taskA and taskB).
- **Repetition Time (TR)** is the "Time of Repetition" of the BOLD sequence in seconds (can be set to -1 for automatic detection).
- **Number of volumes** is the BOLD sequence volume number (can be set to -1 for automatic detection).
- **Slice timing** is the slice order acquisition, if known.
- **Delete start volumes** specifies the number of volumes to be deleted at the beginning of the BOLD sequence.
- **Delete end volumes** specifies the number of volumes to be deleted at the end of the BOLD sequence.

![Workflow - Task fMRI](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/workflow-preferences-task-fmri.png)

***

# Resting State fMRI analysis

Indipendent Component Analysis (ICA) for Resting State fMRI with **MELODIC** (included in FSL), with optional ICA-AROMA[8] denoising.

>[!IMPORTANT]
The Resting State fMRI analysis always runs on FSL MELODIC, whatever the selected Task fMRI engine: it requires FSL. Without FSL the **Resting State fMRI** optional series cannot be enabled.

**Estimated analysis time: approx. 15 minutes.**

```mermaid
flowchart TD
data("<h3><b>Required Data</b></h3>
Resting State fMRI")
analysis("<h3><b>Required Analysis</b></h3>
3D T1w")
steps("<h3><b>Main Steps</b></h3>
DICOM ⮕ Nifti Conversion
Reference volume selection
Scalp removal
Linear registration to reference space
Start/End volumes removal
Image correction (motion correction, outlier removal)
Smoothing
Intensity normalization
<h4><b>With ICA-AROMA</b></h4>
Nonlinear registration to MNI space
ICA analysis and ICA-AROMA noise components classification
Denoising
<h4><b>Final steps</b></h4>
Highpass temporal filtering
ICA analysis
Z-Stat thresholding")
results("<h3><b>Results</b></h3>
<b>fMRI_resting_state/r-thresh_zstat*.nii.gz</b>: thresholded z-stat for detected indipendent components in reference space (files number is variable)
<b>fMRI_resting_state/ica_mix</b>: time courses of the indipendent components")

data-->steps
analysis-->steps
steps-->results

style data fill:#AED6F1,stroke:#5499C7,stroke-width:3px,color:black
style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

> [!TIP]
In the 3D Slicer scene, selecting a component map shows the plot of its time course.

### Resting State fMRI Preferences
- **Repetition Time (TR)** is the "Time of Repetition" of the BOLD sequence in seconds (can be set to -1 for automatic detection).
- **Number of volumes** is the BOLD sequence volume number (can be set to -1 for automatic detection).
- **Delete start volumes** specifies the number of volumes to be deleted at the beginning of the BOLD sequence.
- **Delete end volumes** specifies the number of volumes to be deleted at the end of the BOLD sequence.
- **Independent Components to estimate** specifies the number of ICs that MELODIC try to estimate from data (0 for automatic detection).
- **Threshold for mixture model estimation** is the threshold applied in the statistical mixture model (use 0.5 for alternative hypothesis or a greater value to exclude more false-positives).
- **ICA-AROMA denoising** enables denoising using ICA-AROMA algorithm[8].

![Workflow - Resting State fMRI](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/workflow-preferences-resting-state-fmri.png)

***

# Venous MRA analysis

Analysis of phase contrasts images (in single or two series) to obtain in-skull veins in reference space.

**Estimated analysis time: approx. 15 minutes.**

```mermaid
flowchart TD
data("<h3><b>Required Data</b></h3>
Venous MRA")
analysis("<h3><b>Required Analysis</b></h3>
3D T1w")
steps("<h3><b>Main Steps</b></h3>
DICOM ⮕ Nifti Conversion
Scalp removal and skull mask application
Linear registration to reference space
Angiographic phase detection
Intensity values scaling in 0-100 range")
results("<h3><b>Results</b></h3>
<b>r-veins_mra_inskull.nii.gz</b>: intracranial veins in reference space")

data-->steps
analysis-->steps
steps-->results

style data fill:#AED6F1,stroke:#5499C7,stroke-width:3px,color:black
style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

### Venous MRA Preferences
- **Threshold value for skull removal** sets the threshold value of [-f argument](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/BET/FAQ#What_do_the_-f_and_-g_options_in_BET_do.3F) for BET (FSL BET engine only).
- **antspynet brain-extraction threshold** sets the probability threshold for the antspynet brain mask (antspynet engine only).
- **Venous volume detection mode** specifies how **SWANe** tries to identify the venous volume (i.e.: magnitude images) of the phase contrast sequence: automatic by kurtosis (default), by standard deviation or by mean value, or always the first/second volume.
- **Threshold (%) for 3D Slicer Vein Segment** sets the threshold for 3D reconstruction in 3D Slicer scene, if the software is installed.

![Workflow - Venous MRA](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/workflow-preferences-venous-mra.png)

***

# Venous CT analysis

Analysis of venous Angio-CT phases to obtain in-skull veins in reference space.
Both contrast and non-contrast scans are needed. User may provide up to 3 contrast scans.
Accepts series from **standard** and **cone-beam** CT.

>[!IMPORTANT]
For this analysis 3D Slicer **SurfaceWrapSolidify** module is a mandatory dependency.

**Estimated analysis time: approx. 10 minutes.**

```mermaid
flowchart TD
data("<h3><b>Required Data</b></h3>
Venous CT")
analysis("<h3><b>Required Analysis</b></h3>
3D T1w")
steps("<h3><b>Main Steps</b></h3>
DICOM ⮕ Nifti Conversion
Neck removal
Endocranium segmentation with 3D Slicer and skull mask application
Linear registration to reference space
Linear registration between contrast and non-contrast scans
Summation of contrast-enhanced images followed by subtraction of the non-contrast image
Intensity values scaling in 0-100 range")
results("<h3><b>Results</b></h3>
<b>r-veins_ct_inskull.nii.gz</b>: intracranial veins in reference space")

data-->steps
analysis-->steps
steps-->results

style data fill:#AED6F1,stroke:#5499C7,stroke-width:3px,color:black
style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

### Venous CT Preferences
- **Threshold for skull identification** sets the threshold value for skull identification in Hounsfield Unit. If set to -1 (**Auto**) **SWANe** will use the 3D Slicer automatic threshold.
- **Kernel size for skull smoothing** sets the size in mm of the morphological smoothing kernel (larger = smoother, slower).
- **Iteration for brain extraction** sets the number of shrink-wrap iterations (higher = more accurate, slower).
- **Mesh oversampling factor for brain extraction** sets the surface remeshing resolution (higher = more detail, slower).
- **Threshold (%) for 3D Slicer Vein Segment** sets the threshold for 3D reconstruction in 3D Slicer scene.

![Workflow - Venous CT](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/workflow-preferences-venous-ct.png)

***

# Stereo-EEG CT

Analysis of post-implant CT scans following stereo-EEG catheter placement.

**Estimated analysis time: approx. 15 minutes.**

```mermaid
flowchart TD
data("<h3><b>Required Data</b></h3>
Stereo-EEG CT")
analysis("<h3><b>Required Analysis</b></h3>
3D T1w")
steps("<h3><b>Main Steps</b></h3>
DICOM ⮕ Nifti Conversion
Linear registration to reference space
Scalp removal (maintaining extracerebral portion of stereo-EEG catheters)
Electrode thresholding")
results("<h3><b>Results</b></h3>
<b>r-seeg_electrodes.nii.gz</b>: brain and stereo-EEG catheters in reference space")

data-->steps
analysis-->steps
steps-->results

style data fill:#AED6F1,stroke:#5499C7,stroke-width:3px,color:black
style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px,color:black
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px,color:black
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px,color:black
```

### Stereo-EEG CT Preferences
- **Threshold for electrode identification** sets the threshold value for electrode identification in Hounsfield Unit.
- **Kernel dimension for brain mask erosion** sets the erosion dimension (in mm) of the brain mask. Increase this value if final electrode mask includes skull.

![Workflow - Stereo-EEG CT](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/workflow-preferences-stereo-eeg-ct.png)
