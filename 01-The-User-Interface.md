**SWANe** includes an easy-to-use interface for managing subject records, importing DICOM images, generating and executing workflow, and exporting results.

***

# Home

The **HOME** tab of **SWANe** user interface shows the results of dependency presence and version check processes.

![Home - Dependency Check](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/home-dependencies.png)

The dependencies are grouped in three sections:
- **External mandatory dependencies**: dcm2niix, antspyx, antspynet, dipy and nilearn. They are Python packages installed together with **SWANe**: without them the workflows cannot be generated.
- **External recommended dependencies**: FSL, FreeSurfer and 3D Slicer. Without them some processing engines, some analyses (e.g.: Resting State fMRI requires FSL, recon-all requires FreeSurfer) or the 3D Slicer scene export are not available.
- **External optional dependencies**: Graphviz, used only to draw the workflow charts.

Next to the mandatory dependencies, the **Atlases** column lists the atlases and templates used by **SWANe**, each one with a link to its license.

For each detected dependency the version is shown together with a link to its license.

If a dependency is missing, obsolete or not correctly configured (e.g.: FSL without the en_US.UTF-8 locale, FreeSurfer without its license key), an error or warning message and a link to the referred instructions are displayed.

> [!NOTE]
On Windows the Home tab also shows a note: Windows support is **experimental**, FSL and FreeSurfer are not available natively and the 3D Slicer integration is best-effort (see **[[SWANe on Windows|05-SWANe-on-Windows]]**).


For a complete installation guide, see the **[[Getting Started|03-Getting-Started]]** section of this wiki.

> [!NOTE]
When **SWANe** starts for the first time, the user needs to choose a main working directory to store the subject subfolders.<br>
The user can change the main working directory in the application preferences.

![Choose Subject Folder Message](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/main-working-directory-message.png)<br />

> [!NOTE]
After the selection of the working directory, **SWANe** will start the **[[Configuration Wizard|01-The-User-Interface#configuration-wizard]]**, to guide the user choosing the initial configuration.<br>
The user can restart the **Configuration Wizard** anytime clicking on the option into the **Tools** menu.

***

# Third-party licenses

**SWANe** is a research tool, not a medical device. Several external tools it uses (FSL, FreeSurfer, 3D Slicer, dcm2niix, antspyx, antspynet, dipy) are licensed for non-clinical, non-commercial use only.

At the first launch, and every time the version of one of these tools changes, **SWANe** shows the license of each detected tool, one at a time.
The user must scroll each license to the end and click **I ACCEPT** to continue. If a license is declined, **SWANe** closes.

> [!NOTE]
**SWANe** shows the license file installed with the tool, if available. Otherwise it shows the current online license or, if offline, a copy bundled with **SWANe**: in both cases a message warns that the text may differ from the installed version.

> [!NOTE]
The FSL license is shown even if FSL is not detected, because it also covers the MNI152NLin6Asym template downloaded and used by **SWANe**.

![Third-party licenses - License consent dialog](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/license-consent-dialog.png)

***

# Configuration Wizard

The **Configuration Wizard** guides the user in choosing the computational settings. Every page starts from the current settings, which can always be adjusted later in the **[[Application Settings|01-The-User-Interface#application-settings]]**.

The wizard consists of the following pages:
- **Computer share**: the user chooses how much of the computer **SWANe** can use (**Light**, **Balanced** or **High** profile) and how many subjects can be analysed at the same time. The RAM and CPU cores available for each subject are shown, with a warning if they are too low.
- **Hardware Acceleration** (only if a CUDA-capable NVIDIA GPU is detected): enables the GPU acceleration.
- **Processing engines**: the user chooses the tool used for each processing step (see **[[Processing engines|01-The-User-Interface#processing-engines]]**). Engines whose tools are not installed, or that need more RAM than each subject can use, cannot be selected: hover them to see why. The **Use recommended engines** button selects, for each step, the default engine if it fits the RAM available for each subject, otherwise the next installed engine that fits (e.g.: with less than 6 GB per subject, the FSL tractography engine instead of dipy, if FSL is installed).
- **FreeSurfer Outputs Selection** (only if FreeSurfer is detected): the user chooses the FreeSurfer outputs to generate (cortical parcellation, surfaces, hippocampal/amygdala subfields, full recon-all) and whether to use the FreeSurfer Synth tools.
- **Review**: a summary of the chosen configuration before applying it.

![Configuration Wizard - Computer share](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/configuration-wizard-computer-share.png)

![Configuration Wizard - Processing engines](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/configuration-wizard-processing-engines.png)

![Configuration Wizard - Review](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/configuration-wizard-review.png)

***

# Subject Tab

The user can create or load a subject using the **File** option on the application menu bar.

> [!NOTE]
The **New subject** option will create a new subject subfolder inside the **SWANe** main working directory. This subfolder will contain all the results, logs and info related to this subject and the workflows launched on its series (see the [[Advanced Info|06-Advanced-Info]] section for further details).<br>
After the creation of a subject subfolder, the user can access and modify it using the **Load subject** option and selecting the desired subject subfolder from inside the **SWANe** main working directory.

> [!IMPORTANT]
Blank spaces are not allowed in the subject names and in the main working directory path. Blank spaces in a new subject name are replaced with underscores.

A subject tab consists of three subtabs: **Data load** , **Workflow execution** , and **Results export**.

![Subject Tab](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/subject-tab-new-subject.png)

***

# Data Load subtab

In the **Data load** subtab, the user can select a local folder or an archive (hard-disk, CD, DVD, pen drive, etc.) to scan for looking for DICOM files.

![Data Load - Scanning DICOM folder](https://github.com/LICE-dev/swane/assets/65612564/5e2732ba-5b3f-45f3-a41d-7fbdf9bc8111)

The found series are listed in the right section of the subtab.

> [!IMPORTANT]
The DICOM files must have the same Subject ID, otherwise **SWANe** will return an error.<br>
The Subject ID check has been implemented to avoid the erroneous loading of DICOM files referred to different subjects in the same subject folder.<br>
If DICOM files with different Subject IDs refer to the same subject, the workflows can still be executed by placing the files in different folders based on their Subject IDs.

> [!IMPORTANT]
**SWANe** works on primary, non-derived DICOM images. If the scanned folder contains no valid series, **SWANe** lists the ImageType combinations found that are not accepted.

> [!TIP]
Some data slots have tooltips to help the User to correctly use them.<br>
Move your mouse cursor on <img src="https://github.com/LICE-dev/swane/assets/65612564/e9ec3e62-8fc2-4828-8120-55c25e9320dd" alt="drawing" width="15"/> symbol, if any, to show the tooltip.

![Data Load - Scan DICOM results](https://github.com/LICE-dev/swane/assets/65612564/e4b5c9d6-724f-4691-9dbe-b13ddc948e65)

The user can select and copy a series to the subject's chart using one of the **Import** buttons in the left section.

It is also possible to delete a series from the subject's chart using the **Clear** button.

> [!IMPORTANT]
The **3D T1w** series is mandatory for the start of the workflow.

> [!TIP]
Turning on the **Automatic series classification** option into the **Global Settings**, **SWANe** will try to automatically classify the series found during the scan and will ask the user to confirm the import into the suggested series slot.

![Data Load - Series Import](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/data-load-series-loaded.png)

***

# Workflow subtab

The **Workflow execution** subtab will be accessible after the load of at least the 3D T1w Series in the **Data load** subtab and only if all the mandatory dependencies are detected.

In the **Workflow execution** subtab, the user can manage the preferences and execution of workflow types.

It is possible to choose between two sets of preset analyses preferences, labelled as **Structural** and **Morpho-Functional**.

> [!NOTE]
At its creation, a subject inherits its **Workflow Preferences** from the application **Default Workflow Preferences** the user can set up via the homonym option under the **Tools** option on the application menu bar.

The user can set up the subject-specific workflow preferences by clicking the **Workflow preferences** button.

> [!IMPORTANT]
The **Subject Workflow Preference Window** will show only the tabs relative to a loaded series.<br>
The tabs relative to missing series will be automatically hidden.

![Workflow - Subject Workflow Preferences](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/workflow-preferences-3d-t1w.png)

> [!IMPORTANT]
If an external dependency (e.g.: FreeSurfer for recon-all) or series (e.g.: DTI for tractography) is missing, relative analysis preferences will be hidden or disabled.<br>
Preferences that are used only by a specific processing engine (e.g.: the antspynet threshold, used only by the antspynet brain extraction engine, or the BET options, used only by the FSL BET engine) are hidden when another engine is selected.

After setting preferences and clicking the **Generate SWANe Workflow** button, **SWANe** will show the list of the chosen analyses on the left section of the tab.

> [!NOTE]
During the first workflow generation **SWANe** downloads the templates and the models it needs (TemplateFlow templates, antspynet brain extraction models and, for the dipy tractography engine, the HCP842 bundle atlas). An internet connection is required and the download can take some minutes. The downloaded files are reused by the following workflows.


The user can select one of the analyses on the left section to expand it, show its step list and display the workflow chart in the right section of the tab.

![Workflow - Workflow Chart](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/workflow-execution-generated-chart.png)

The user can start the workflow by clicking on the **Execute SWANe Workflow** button.

**SWANe** will display a status icon next to the steps of each analysis.

> [!IMPORTANT]
In case of error during the execution of one of the scheduled steps, **SWANe** will continue with the other analyses, if possible.

> [!NOTE]
If the subject has already been analyzed, **SWANe** asks whether to resume the previous analysis or to start a new execution. If an existing FreeSurfer folder is found, **SWANe** asks whether to keep or delete it.


By selecting a single step of the workflow the User can visualize:
- the tool used, with a link to its **[[Tool References|01-The-User-Interface#tool-references]]**
- the execution status and time
- the execution folder, which can be opened in the file manager
- the executed command, if any
- the CPU and RAM usage (if the **Enable resource monitor** option is active)
- the crash file, in case of error
- the output files and/or statistics, which can be opened in the file manager or in 3D Slicer

![Workflow - Step Info](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/workflow-execution-step-info.png)

***

# Results Export subtab

The **Results export** subtab will be accessible after the first successful workflow execution of the subject.

In the **Results export** subtab, the user can view the results of the tests performed on the subject during the current or previous sessions.

![Results - Results Subtab](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/results-export-tab.png)

> [!WARNING]
If the **results** folder is missing inside the subject folder, this subtab will be disabled until a new workflow execution is completed successfully for the subject.

The subtab provides three buttons:
- **Create/Update Slicer scene**: if the recommended external dependency **3D Slicer** is installed in the system, exports the analyses results to a 3D Slicer scene. In case of a new analysis remember to update the scene.
- **Visualize scene into Slicer**: opens the exported scene in 3D Slicer.
- **Open results folder**: opens the subject **results** folder in the file manager.

**SWANe** will generate a 3D model of the tractography results and display functional maps on cortical surfaces, if available.

> [!TIP]
For the Resting State fMRI results, selecting an independent component map in 3D Slicer automatically shows the plot of its time course.

![Results - 3D Slicer Export](https://github.com/LICE-dev/swane/assets/65612564/12d86cc9-867a-44d5-af1b-b0081cef6be2)

***

# Application Settings

The user can customize the application settings using the **Tools --> Application Settings** window on the application menu bar.

> [!NOTE]
Some settings require a restart of **SWANe**: in that case the save button will close and restart the application.

The application settings consist in five subsections:

### Global settings
The base settings of the application:
- **Main working directory** is the folder containing all the subject subfolders.
- **3D Slicer path** is the path of the 3D Slicer executable. Leave it empty to let **SWANe** search for it.
- **Default workflow** is the workflow preset (**Structural** or **Morpho-Functional**) applied to new subjects.
- **Automatic series classification** enables the automatic classification of the series found during the DICOM folder scan.

![Application Settings - Global settings](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/application-settings-global.png)

### Performance
The options that affect the performance of the analyses.
- **Subject tab limit** is the maximum number of subjects the user can open (and analyse) at the same time.
- **CPU core limit per subject** is the maximum number of CPU cores each subject workflow can use at the same time (-1 for no limit).
- **Estimated RAM allocation per subject** is the maximum RAM each subject workflow can use. All the subject tabs together cannot use more than 90% of the RAM.
- **Enable CUDA for GPUable commands** enables the use of the GPU computing if an NVIDIA GPU is available on the machine.
- **GPU process limit per subject** is the maximum analysis steps each subject workflow can execute at the same time using the GPU (it should not exceed the number of physical GPU on the machine).
- **Enable resource monitor** records the CPU and RAM usage of each analysis step.

> [!TIP]
The easiest way to set the performance options is the **[[Configuration Wizard|01-The-User-Interface#configuration-wizard]]**, which computes them from the chosen computer share.

![Application Settings - Performance settings](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/application-settings-performance.png)

### Processing engines
The tools used for each processing step. An engine cannot be selected if its tools are not installed or if it needs more RAM than the **Estimated RAM allocation per subject**: move the mouse cursor on it to see why.

| **Setting** | **Available engines** | **Default** |
| --- | --- | --- |
| **Brain extraction engine** | ANTs (antspynet), FSL BET, FreeSurfer SynthStrip | ANTs (antspynet) |
| **Registration engine** | ANTs (antspyx), FSL (FLIRT/FNIRT), FreeSurfer SynthMorph | ANTs (antspyx) |
| **Tractography engine** | dipy (CSD + RecoBundles), FSL (XTRACT/probtrackx2) | dipy (CSD + RecoBundles) |
| **Segmentation engine** | ANTs (antspyx Atropos), FSL (FAST) | ANTs (antspyx Atropos) |
| **Task fMRI engine** | Python (nilearn/scikit-learn), FSL (FEAT) | Python (nilearn/scikit-learn) |

The default engines do not need FSL. The FSL engines can be selected only if FSL is installed (it is not available on Windows): if FSL is not detected, a stored FSL engine choice falls back to the default engine.

> [!NOTE]
The Resting State fMRI analysis always runs on FSL MELODIC, whatever the Task fMRI engine: it requires FSL.

The FreeSurfer Synth tools (SynthStrip, SynthMorph, SynthSeg, Synth recon-all) require FreeSurfer 8.1.0 and a lot of RAM. **SWANe** will automatically disable them if the RAM allocated to each subject is not enough.
- **Use Synth tools during recon-all** enables the Synth tools in the FreeSurfer recon-all analysis.
- **Limit Synth tools to 3 CPU cores** caps the CPU usage of the Synth tools instead of following the general CPU core limit (requires more than 3 CPU cores allocated per subject).

![Application Settings - Processing engines](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/application-settings-processing-engines.png)

### Optional series
Activates the workflow optional series for:
- Venous MRA - Phase contrast
- Venous CT
- Stereo-EEG CT
- 2D Flair (coronal, sagittal, transverse)
- 2D T2 coronal
- Task fMRI (up to 3 sequences)
- Resting State fMRI (requires FSL)

![Application Settings - Optional series](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/application-settings-optional-series.png)

### Mail settings
The mail manager configuration window. It can be configured like any other mail client.
- **Enabled** toggles on/off the mail report sending service. If enabled, a mail report will be sent to the chosen email at each workflow completion.
- **Address** is the POP3/IMAP address of the mail host.
- **Port** is the port indicated in the mail host documentation.
- **Username** is the username used to log into the email. Usually it's the email address (e.g.: yourname@yourdomain.ext).
- **Password** is password used to log into the email. SWANe will encrypt this data to protect it.
- **Use SSL** allows the activation of SSL security protocol, if required by the mail host.
- **Use TLS** allows the activation of TLS security protocol, if required by the mail host. Not used if Use SSL is active.

The **Test email settings** button sends a test mail using the current settings.

![Application Settings - Mail settings](https://raw.githubusercontent.com/LICE-dev/swane/main/assets/wiki/application-settings-mail.png)

***

# Default Workflow Preferences

The user can customize the default workflow preferences using the **Tools --> Default Workflow Preferences** window on the application menu bar.

The default workflow preferences window contains a subsection for each of the analyses that can be managed with SWANe.

At the creation of a subject, the default workflow preferences will be inherited by the specific subject workflow preferences.<br />
The user can customize the subject workflow preferences as explained in the **[[Workflow subtab|01-The-User-Interface#workflow-subtab]]** section.

The **Reset workflow settings to default** button restores the application default values. In the subject workflow preferences, the **Apply default workflow settings** button applies the Default Workflow Preferences to the subject.

***

# Shutdown at Workflow end

If the **Tools --> Shutdown at Workflow end** option is enabled, **SWANe** turns off the computer when all the started analyses end without errors.<br/>
This option is disabled at every **SWANe** start.

***

# Tool References

**Tool References** includes information about all the tools used by **SWANe**.
For each tool the following information are shown:
- the command/name of the tool.
- the official website.
- the list of scientific references.

The tools are grouped by package (e.g.: FSL, FreeSurfer, ANTs, dipy) and can be filtered with the search field.

To access the Tool References click on the option into the **Help** menu.
The Tool References is accessible also from the **Workflow Step** information.

***

# SWANe Assistant

**SWANe Assistant** is a **GPTs** designed to help users understand and use SWANe software and documentation.
It can answer questions related to technical texts, manuals, and guides, offering clear and contextualized explanations.
When necessary, it can also propose solutions to technical problems related to the installation, configuration, or use of tools and software described in the documentation.

The assistant:
- Reads and interprets documents attached or provided by the user.
- Answers questions about the documentation coherently and accurately.
- Suggests possible technical solutions, even when information is incomplete.
- Specifies when important details are missing and asks questions for clarification.
- Uses clear, technical language, adapted to the user's level.
- When possible, provides the user the source of the solution proposed, both on SWANe documentation or external documentation.

You can access the GPTs using the **SWANe Assistant** button in the footer bar of SWANe Client, or following this [**link**](https://chatgpt.com/g/g-68e14421a54c8191a2110a831824f1e9-swaneassistant/).
