**SWANe** is structured in two parallel workflows:

- The **Morpho-Functional** workflow is intended as instrument to better characterize the Epileptogenic Zone (EZ), by inspecting the results of different imaging modalities such as high-resolution anatomical images (cortical thickness from T13D, voxel based morphometry on T13D and FLAIR3D), PET and ASL. This workflow is not intended to substitute the electroclinical and routinary imaging investigations but instead is conceived for research purposes in order to better investigate the EZ at single patient level;
- The **Structural** workflow aims to build up the multimodal 3D scene of all imaging modalities merged together in patient individual space and allow a better visualization of relationships between EZ/lesion and white matter tracts, PET and ASL alterations. Task-based fMRI analyses and pial/white brain surfaces.

The two workflows are not rigidly independent but each of them might be personalized with additional analyses (pertaining to the other workflow).

The analyses of each module for both workflows are described in detail later in the manual.

To summarize, **SWANe** includes the following analysis:

- **Morpho-Functional Workflows:**
  - 3D T1w;
  - 3D Flair;
  - 2D Cor/Sag/Tra Flair;
  - Post-contrast 3D T1w;
  - FreeSurfer;
  - FlaT1;
  - PET & Arterial Spin Analysis (ASL);

- **Structural Workflows:**
  - Diffusion Tensor Imaging processing;
  - Tractography;
  - Task fMRI;
  - Venous MRA.

> :information_source: **Info**<br>
Some of these analyses are optional or can be customized.
In the following paragraphs this guide specifies which preferences are related to each workflow.
The user set these preferences in the **Workflow preferences window**.

> :warning: **Warning**<br>
Due the complexity of some of the analyses, some of them could take some time, especially on old computers.
In the next paragraphs a rough estimation of the computation time will be given for each analysis.
The estimation is based on an Intel i5 8th Gen. 6-core CPU with 8 GB RAM.

***

### 3D T1w analysis
Generate T13D Nifti files to use as reference.

**Estimated analysis time: \< 1 min.**

```mermaid
flowchart TD
data("<h3><b>Required Data</b></h3>
3D T1w")
steps("<h3><b>Main Steps</b></h3>
DICOM ⮕ Nifti Conversion
Scalp Removal")
results("<h3><b>Results</b></h3>
<b>ref.nii.gz</b>: T13D Nifti file
<b>ref_brain.nii.gz</b>: skull stripped T13D Nifti file")

data-->steps
steps-->results

style data fill:#AED6F1,stroke:#5499C7,stroke-width:3px
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px
```

***

### 3D Flair analysis

Generate 3D Flair Nifti files and perform linear registration to reference space.

**Estimated analysis time: ± 1 hour.**

```mermaid
flowchart TD
data("<h3><b>Required Data</b></h3>
3D Flair")
analysis("<h3><b>Required Analysis</b></h3>
3D T1w")
steps("<h3><b>Main Steps</b></h3>
DICOM ⮕ Nifti Conversion
Scalp Removal
Linear registration to reference space")
results("<h3><b>Results</b></h3>
<b>r-flair_brain.nii.gz</b>: skull stripped 3D Flair Nifti file")

data-->steps
analysis-->steps
steps-->results

style data fill:#AED6F1,stroke:#5499C7,stroke-width:3px
style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px
```

***

### 2D Cor/Sag/Tra Flair analysis

Generate 2D Flair Nifti files and perform linear registration to reference space.

**Estimated analysis time: ± 1 hour.**

```mermaid
flowchart TD
data("<h3><b>Required Data</b></h3>
3D Flair")
analysis("<h3><b>Required Analysis</b></h3>
3D T1w")
preferences("<h3><b>2D Flair Preferences</b></h3>
<b>Coronal</b> OR <b>Sagittal</b> OR <b>Trasverse</b>")
steps("<h3><b>Main Steps</b></h3>
DICOM ⮕ Nifti Conversion
Scalp Removal
Linear registration to reference space")
results("<h3><b>Results</b></h3>
<b>r-flair2d_cor/sag/tra_brain.nii.gz</b>: skull stripped 2d Flair Nifti file")

data-->steps
analysis-->steps
preferences-->steps
steps-->results

style data fill:#AED6F1,stroke:#5499C7,stroke-width:3px
style analysis fill:#EDBB99,stroke:#DC7633,stroke-width:3px
style preferences fill:#D2B4DE,stroke:#8E44AD,stroke-width:3px
style steps fill:#ABEBC6,stroke:#2ECC71,stroke-width:3px
style results fill:#E6B0AA,stroke:#CD6155,stroke-width:3px
```

![Shape24](RackMultipart20231204-1-abwxnz_html_3abfd5e423d568b9.gif) ![Shape23](RackMultipart20231204-1-abwxnz_html_d2ee0f64af661cac.gif)

**Required Analysis**

3D T1w

**Required Data**

2D Flair

![Shape25](RackMultipart20231204-1-abwxnz_html_7b7e858ed21712e3.gif)

**2D Flair Preference**

**Coronal** OR **Sagittal** OR **Trasverse**

![Shape26](RackMultipart20231204-1-abwxnz_html_ed6945fd7d197347.gif)

![Shape27](RackMultipart20231204-1-abwxnz_html_a4360c718bd6bd21.gif)

**Main Steps**

DICOM  Nifti Conversion

Scalp Removal

Linear registration to reference space

![Shape28](RackMultipart20231204-1-abwxnz_html_ed6945fd7d197347.gif)

![Shape29](RackMultipart20231204-1-abwxnz_html_dd9669bd26f99e9f.gif)

**Results**

**r-flair2d\_cor/sag/tra\_brain.nii.gz** : skull stripped 2D Flair Nifti file

### Post-contrast 3D T1w analysis

Generate post-contrast 3D T1w NIFTI files and perform linear registration to T13D reference space.

Generate 3D Flair Nifti files and perform linear registration to reference space.

**Estimated analysis time: ± 1 hour.**

![Shape31](RackMultipart20231204-1-abwxnz_html_3abfd5e423d568b9.gif) ![Shape30](RackMultipart20231204-1-abwxnz_html_d2ee0f64af661cac.gif)

**Required Analysis**

3D T1w

**Required Data**

Post-Contrast 3D T1w

![Shape32](RackMultipart20231204-1-abwxnz_html_c8044da0e672d2dc.gif)

![Shape33](RackMultipart20231204-1-abwxnz_html_a4360c718bd6bd21.gif)

**Main Steps**

DICOM  Nifti Conversion

Scalp Removal

Linear registration to reference space

![Shape34](RackMultipart20231204-1-abwxnz_html_ed6945fd7d197347.gif)

![Shape35](RackMultipart20231204-1-abwxnz_html_dd9669bd26f99e9f.gif)

**Results**

**r-mdc\_brain.nii.gz** : skull stripped Post-Contrast 3D T1w Nifti file

### FreeSurfer analysis

Perform FreeSurfer[3] cortical reconstruction and, if enabled, segmentation of the hippocampal substructures and the nuclei of the amygdala.

**Estimated analysis time: ± 10 hours.**

![Shape36](RackMultipart20231204-1-abwxnz_html_e4a1d8fca21720ad.gif)

**Required Analysis**

3D T1w

![Shape38](RackMultipart20231204-1-abwxnz_html_4e5490c43cd3592c.gif) ![Shape37](RackMultipart20231204-1-abwxnz_html_71c7351f1442106.gif)

**FreeSurfer Hippocampal Subfields Preference**

Enables the **segmentation of the hippocampal** and the **amygdala substructures analysis**

**FreeSurfer Analysis Preference**

Enables this analysis

![Shape39](RackMultipart20231204-1-abwxnz_html_c8044da0e672d2dc.gif)

![Shape40](RackMultipart20231204-1-abwxnz_html_34e5af8e6adf70f9.gif)

**Main Steps**

Recon-all cortical reconstruction process

Linear transformation of cortical segmentation in reference space

White matter and basal ganglia/thalami (BGT) extraction

Hippocampal and amygdala segmentation ( **optional** )

![Shape41](RackMultipart20231204-1-abwxnz_html_ed6945fd7d197347.gif)

![Shape42](RackMultipart20231204-1-abwxnz_html_72d3a6890f9aea74.gif)

**Results**

**rh.pial** : right hemisphere pial surface

**lh.pial** : left hemisphere pial surface

**rh.white** : right hemisphere white matter surface

**lh.white** : left hemisphere white matter surface

**r-aparc\_aseg.mgz** : aparc parcellation in T13D reference space

**rh.hippoAmygLabels.mgz** : right side labels from segmentation of the hippocampal and amygdala substructures

**lh.hippoAmygLabels.mgz** : left side labels from segmentation of the hippocampal and amygdala substructures

### FlaT1 analysis

Create a junction[5,6] and extension[7] z-score map based on 3D T1w, 3D Flair and a mean template.

**Estimated analysis time: ± 1 hour.**

![Shape43](RackMultipart20231204-1-abwxnz_html_d2ea334887d7db41.gif)

**Required Analysis**

3D T1w

3D Flair

![Shape44](RackMultipart20231204-1-abwxnz_html_819f6b072592f12f.gif)

**FLAT1 Preference**

**Coronal** OR **Sagittal** OR **Trasverse**

![Shape45](RackMultipart20231204-1-abwxnz_html_c8044da0e672d2dc.gif)

![Shape46](RackMultipart20231204-1-abwxnz_html_51a072d14db2829d.gif)

**Main Steps**

Nonlinear registration to MNI atlas

Segmentation of white matter, grey matter, CFS

Flair/T1 normalization (binary flair)

Outliers and cerebellum removal

External percentiles removal for gray white matter and gray matter distribution

Junction and z-score map calculation

Brain/cerebellum grey matter normalization

Extension and z-score map calculation

![Shape47](RackMultipart20231204-1-abwxnz_html_ed6945fd7d197347.gif)

![Shape48](RackMultipart20231204-1-abwxnz_html_880585cec2594d41.gif)

**Results**

**r-extension\_z.nii.gz** : extension z-score map in reference space

**r-junction\_z.nii.gz** : junction z-score map in reference space

**r-binary\_flair.nii.gz** : binary flair in reference space

### PET & Arterial Spin Labeling (ASL) analysis

Analysis for:

- Registration to reference;
- Z-score and asymmetry index maps;
- Projection on FreeSurfer pial surface.

**Estimated analysis time: ± 10 hours.**

![Shape49](RackMultipart20231204-1-abwxnz_html_c085ade03d08c20e.gif) ![Shape50](RackMultipart20231204-1-abwxnz_html_b54796829c01309a.gif)

**Required Data**

PET or ASL

**Required Analysis**

3D T1w

FreeSurfer ( **optional** )

![Shape51](RackMultipart20231204-1-abwxnz_html_819f6b072592f12f.gif)

**Asymmetry Index Map for ASL & PET Preference**

Enables the asymmetry index calculation

![Shape52](RackMultipart20231204-1-abwxnz_html_c8044da0e672d2dc.gif)

![Shape53](RackMultipart20231204-1-abwxnz_html_56938364c3b51007.gif)

**Main Steps**

DICOM  Nifti conversion

Brain mask for Scalp removal

Linear registration to reference space

Smoothing

**With Asymmetry index preference enabled**

Nonlinear registration to symmetric atlas

Asymmetry index calculation

**With FreeSurfer analysis available**

Intensity normalization compared to BGT

Maps projection on RH/LH pial surface

![Shape54](RackMultipart20231204-1-abwxnz_html_c8044da0e672d2dc.gif)

![Shape55](RackMultipart20231204-1-abwxnz_html_8b21e9c67d08eaa2.gif)

**Results**

**r-pet/asl.nii.gz** : functional map in reference space

**With FreeSurfer**

**r-pet/asl\_zscore.nii.gz** : z-score statistics compared to BGT

**pet/asl\_surf\_rh/lh.mgz** : map projection on RH/LH pial surface

**pet/asl\_zscore\_surf\_rh/lh.mgz** : z-score map projection on RH/LH pial surface

**With Asymmetry Index**

**r-pet/asl\_ai.nii.gz** : asymmetry index in reference space

**pet/asl\_ai\_surf\_rh/lh.mgz** : asymmetry index projection on RH/LH pial surface

### Diffusion Tensor Imaging preprocessing

DTI preprocessing workflow and fractional anisotropy calculation.

**Estimated analysis time: ± 1 hour.**

![Shape57](RackMultipart20231204-1-abwxnz_html_3abfd5e423d568b9.gif) ![Shape56](RackMultipart20231204-1-abwxnz_html_d2ee0f64af661cac.gif) ![Shape58](RackMultipart20231204-1-abwxnz_html_819f6b072592f12f.gif)

**Required Analysis**

3D T1w

**Required Data**

Diffusion Tensor Imaging

**DTI Tractography Preference**

Enables the Bayesian estimation of diffusion parameters

![Shape59](RackMultipart20231204-1-abwxnz_html_c8044da0e672d2dc.gif)

![Shape60](RackMultipart20231204-1-abwxnz_html_fa3345ab129591b8.gif)

**Main Steps**

DICOM  Nifti conversion

B0 extraction

Scalp removal

Linear registration to reference space

Eddy current and motion artifacts correction

DTI metrics calculation

Bayesian estimation of diffusion parameters ( **optional** )

![Shape61](RackMultipart20231204-1-abwxnz_html_ed6945fd7d197347.gif)

![Shape62](RackMultipart20231204-1-abwxnz_html_f5898b79dcf32fe2.gif)

**Results**

**r-FA.nii.gz:** fractional anisotropy map in reference space

### Tractography

Tractography execution for chosen tract using FSL xtract protocols.

![Shape63](RackMultipart20231204-1-abwxnz_html_338d07104032f961.gif)

**Required Analysis**

3D T1w

DTI Preprocessing

**Estimated analysis time: ± 12 hours.**

![Shape64](RackMultipart20231204-1-abwxnz_html_4e5490c43cd3592c.gif) ![Shape65](RackMultipart20231204-1-abwxnz_html_71c7351f1442106.gif)

**DTI Tractography Preference**

Enables the Bayesian estimation of diffusion parameters

**Tractography Settings Preference**

Enables specific tract reconstractions

![Shape66](RackMultipart20231204-1-abwxnz_html_ed6945fd7d197347.gif)

![Shape67](RackMultipart20231204-1-abwxnz_html_6e46bbf42085bf2a.gif)

**Main Steps**

Nonlinear registration to xtract protocol atlas space

Nonlinear transformation of protocol ROIs in reference space

Parallelized tractography with random seeds

Inverted parallelized tractography ( **if required by protocol** )

Sum of tractographies results

![Shape68](RackMultipart20231204-1-abwxnz_html_ed6945fd7d197347.gif)

![Shape69](RackMultipart20231204-1-abwxnz_html_299158b016afe6e0.gif)

**Results**

**r-rh/lh\_tractname.nii.gz:** RH/LH connectivity distribution in reference space

**r-rh/lh\_tractname\_waytotal:** text file containing a single number corresponding to the total number of generated tracts not rejected by inclusion/exclusion mask criteria for RH/LH side

### Task fMRI analysis

fMRI first level analysis for a single or double task with constant task-rest paradigm.

Up to three different fMRI run can be loaded and analyzed with different parameters.

**Estimated analysis time: ± 1 hour.**

![](RackMultipart20231204-1-abwxnz_html_434e82d1239af79d.png)

**Fig. 11 - fMRI analysis preferences**

![Shape71](RackMultipart20231204-1-abwxnz_html_7a1f7bb0aafc302.gif) ![Shape70](RackMultipart20231204-1-abwxnz_html_70038e8922a157f7.gif)

**Required Analysis**

3D T1w

**Required Data**

Task fMRI 0/1/2

![Shape72](RackMultipart20231204-1-abwxnz_html_5da74dcacc611c71.gif)

**fMRI 0/1/2 Preferences**

Set the fMRI anlysis preferences for each loaded run

**Task names** : names of the tasks

**Task duration** : duration in seconds of the tasks (only paradigm with constant duration of both tasks is supported)

**Rest duration** : duration in seconds of the rest periods (only paradigm with constant duration of both tasks is supported)

**TR** : times of repetition in seconds (if set to **auto** the preference will be auto detected)

**Number of EPI runs** : EPI runs contained in current sequence (if set to **auto** the preference will be auto detected)

**Block design** : one between **rArA** (rest-taskA-rest-taskA) and **rArBrArB** (rest-taskA-rest-taskB-rest-taskA-rest-taskB). If rArA is selected, Task B will be ignored

**Slice timing** : one among **Unknown** (correction disabled), **Regular Up** , **Regular Down** , **Interleaved** for slice timing correction

**Delete start/end volumes** : volumes to discard from start and end of the sequence

![Shape73](RackMultipart20231204-1-abwxnz_html_c8044da0e672d2dc.gif)

![Shape74](RackMultipart20231204-1-abwxnz_html_e149a2b8a99c95eb.gif)

**Main Steps**

DICOM  Nifti conversion

Reference volume selection

Scalp removal

Linear registration to reference space

Start/End volumes removal

Smoothing

Image correction (motion and slice timing correction, outlier removal, denoising)

Intensity normalization

Highpass temporal filtering

Design specific file generation

General linear model estimation

Cluster extraction

![Shape75](RackMultipart20231204-1-abwxnz_html_c8044da0e672d2dc.gif)

![Shape76](RackMultipart20231204-1-abwxnz_html_7adcec66874ca1be.gif)

**Results**

**For rArA design**

**r-fMRI\_0\_cluster\_TaskA\_versus\_Rest.nii.gz:** cluster of activation (task vs rest) in reference space;

**For rArBrArB design**

**r-fMRI\_0\_cluster\_TaskA\_versus\_TaskB.nii.gz:** cluster of activation (task A vs task B) in reference space;

**r-fMRI\_0\_cluster\_TaskB\_versus\_TaskA.nii.gz:** cluster of activation (task B vs task A) in reference space.

### Venous MRA analysis

Analysis of phase contrasts images (in single or two series) to obtain in-skull veins in reference space.

**Estimated analysis time: ± 1 hour.**

![Shape78](RackMultipart20231204-1-abwxnz_html_7a1f7bb0aafc302.gif) ![Shape77](RackMultipart20231204-1-abwxnz_html_70038e8922a157f7.gif)

**Required Analysis**

3D T1w

**Required Data**

Venous MRA

![Shape79](RackMultipart20231204-1-abwxnz_html_ed6945fd7d197347.gif)

![Shape80](RackMultipart20231204-1-abwxnz_html_4d890a7bd9b52d59.gif)

**Main Steps**

DICOM  Nifti conversion

Scalp removal and skull mask application

Linear registration to reference space

Angiographic phase detection

Intensity values scaling in 0-100 range

![Shape81](RackMultipart20231204-1-abwxnz_html_c8044da0e672d2dc.gif)

![Shape82](RackMultipart20231204-1-abwxnz_html_dd9669bd26f99e9f.gif)

**Results**

**r-veins-inskull.nii.gz:** intracranial veins in reference space

### ![Shape88](RackMultipart20231204-1-abwxnz_html_c7ef24408d2f24aa.gif) ![Shape85](RackMultipart20231204-1-abwxnz_html_7e187ff54429a9c6.gif) ![Shape83](RackMultipart20231204-1-abwxnz_html_7e187ff54429a9c6.gif) ![Shape84](RackMultipart20231204-1-abwxnz_html_7e187ff54429a9c6.gif) ![Shape86](RackMultipart20231204-1-abwxnz_html_7e187ff54429a9c6.gif) ![Shape87](RackMultipart20231204-1-abwxnz_html_7e187ff54429a9c6.gif)

**3D Flair**

**2D Flair**

**3D T1w**

**Post-Contrast 3D T1w**

**PET or ASL**

**Morpho-Functional Inputs**

**Morpho-Functional Workflows Summary**

![Shape95](RackMultipart20231204-1-abwxnz_html_1f9c5e29fd7b501a.gif) ![Shape91](RackMultipart20231204-1-abwxnz_html_1f9c5e29fd7b501a.gif) ![Shape90](RackMultipart20231204-1-abwxnz_html_1f9c5e29fd7b501a.gif) ![Shape94](RackMultipart20231204-1-abwxnz_html_1f9c5e29fd7b501a.gif) ![Shape93](RackMultipart20231204-1-abwxnz_html_1f9c5e29fd7b501a.gif) ![Shape89](RackMultipart20231204-1-abwxnz_html_1f9c5e29fd7b501a.gif) ![Shape92](RackMultipart20231204-1-abwxnz_html_1f9c5e29fd7b501a.gif)

**FLAT1**

**Post-Contrast 3D T1w**

**FreeSurfer**

**PET & ASL**

**3D Flair**

**2D Cor/Sag/Tra Flair**

**3D T1w**

![Shape117](RackMultipart20231204-1-abwxnz_html_c4aa59f969508e2b.gif) ![Shape96](RackMultipart20231204-1-abwxnz_html_6847d92fe51bdc1.gif) ![Shape107](RackMultipart20231204-1-abwxnz_html_112a8d50fa469c7e.gif) ![Shape105](RackMultipart20231204-1-abwxnz_html_7c2c60579cf7394d.gif) ![Shape103](RackMultipart20231204-1-abwxnz_html_7c2c60579cf7394d.gif) ![Shape104](RackMultipart20231204-1-abwxnz_html_7c2c60579cf7394d.gif) ![Shape102](RackMultipart20231204-1-abwxnz_html_7c2c60579cf7394d.gif) ![Shape101](RackMultipart20231204-1-abwxnz_html_7c2c60579cf7394d.gif) ![Shape100](RackMultipart20231204-1-abwxnz_html_7c2c60579cf7394d.gif) ![Shape106](RackMultipart20231204-1-abwxnz_html_7d2b6a5e00d84a87.gif) ![Shape116](RackMultipart20231204-1-abwxnz_html_7eff9486fd78281b.gif) ![Shape109](RackMultipart20231204-1-abwxnz_html_fa8e5cd8fa456fbb.gif) ![Shape108](RackMultipart20231204-1-abwxnz_html_405e71916c516da7.gif) ![Shape112](RackMultipart20231204-1-abwxnz_html_783dde027bad22b0.gif) ![Shape115](RackMultipart20231204-1-abwxnz_html_3c717b0a82febb51.gif) ![Shape114](RackMultipart20231204-1-abwxnz_html_3c717b0a82febb51.gif) ![Shape99](RackMultipart20231204-1-abwxnz_html_f1a6fcb3f5ecd002.gif) ![Shape97](RackMultipart20231204-1-abwxnz_html_3c717b0a82febb51.gif) ![Shape98](RackMultipart20231204-1-abwxnz_html_3c717b0a82febb51.gif) ![Shape110](RackMultipart20231204-1-abwxnz_html_89934515dc5f9c7.gif) ![Shape111](RackMultipart20231204-1-abwxnz_html_d5aa4f575470ba21.gif) ![Shape113](RackMultipart20231204-1-abwxnz_html_c983cf1dc180c7d0.gif)

**3D T1w Outputs**

**FLAT1 Outputs**

**PET/ASL Outputs**

**FreeSurfer Outputs**

**Post-Contrast 3D T1w Outputs**

**2D Cor/Sag/Tra Flair Outputs**

**3D Flair Outputs**

**Morpho-Functional Results**

### ![Shape121](RackMultipart20231204-1-abwxnz_html_c7ef24408d2f24aa.gif) ![Shape118](RackMultipart20231204-1-abwxnz_html_d657ab5d387768c4.gif) ![Shape120](RackMultipart20231204-1-abwxnz_html_ca6a7d2191bee000.gif) ![Shape119](RackMultipart20231204-1-abwxnz_html_ca6a7d2191bee000.gif)

**Diffusion Tensor Imaging**

**Task fMRI**

**Venous MRA**

**Structural Inputs**

**Structural Workflows Summary**

![Shape125](RackMultipart20231204-1-abwxnz_html_1f9c5e29fd7b501a.gif) ![Shape124](RackMultipart20231204-1-abwxnz_html_1f9c5e29fd7b501a.gif) ![Shape122](RackMultipart20231204-1-abwxnz_html_1f9c5e29fd7b501a.gif) ![Shape123](RackMultipart20231204-1-abwxnz_html_1f9c5e29fd7b501a.gif)

**Venous MRA**

**Task fMRI**

**Tractography**

**Diffusion Tensor Imaging Preprocessing**

![Shape141](RackMultipart20231204-1-abwxnz_html_93b11585190ccf4f.gif) ![Shape137](RackMultipart20231204-1-abwxnz_html_ad1f0b3eee7e9897.gif) ![Shape130](RackMultipart20231204-1-abwxnz_html_5902bb045630adf1.gif) ![Shape135](RackMultipart20231204-1-abwxnz_html_5902bb045630adf1.gif) ![Shape136](RackMultipart20231204-1-abwxnz_html_c79ebe93d5579dfc.gif) ![Shape131](RackMultipart20231204-1-abwxnz_html_5c2d0bc6936dfafc.gif) ![Shape132](RackMultipart20231204-1-abwxnz_html_3c717b0a82febb51.gif) ![Shape134](RackMultipart20231204-1-abwxnz_html_3c717b0a82febb51.gif) ![Shape140](RackMultipart20231204-1-abwxnz_html_4d9f4adf1ec739ff.gif) ![Shape139](RackMultipart20231204-1-abwxnz_html_1519f6258d552545.gif) ![Shape138](RackMultipart20231204-1-abwxnz_html_92971dbc3404376d.gif) ![Shape133](RackMultipart20231204-1-abwxnz_html_3c717b0a82febb51.gif) ![Shape129](RackMultipart20231204-1-abwxnz_html_5902bb045630adf1.gif) ![Shape128](RackMultipart20231204-1-abwxnz_html_dfa4b9ae5121a554.gif) ![Shape127](RackMultipart20231204-1-abwxnz_html_9110caf4c8e363b7.gif) ![Shape126](RackMultipart20231204-1-abwxnz_html_f63a8441d6d7d148.gif)

**DTI Preprocessing Output**

**Tractography Outputs**

**Task fMRI Outputs**

**Venous MRA Outputs**

**3D T1w Outputs**

**Morpho-Functional Results**

**Structural Results**