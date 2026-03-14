**SWANe** includes an easy-to-use interface for managing subject records, importing DICOM images, generating and executing workflow, and exporting results.

***

# Home

The **HOME** tab of **SWANe** user interface shows the results of dependency presence and version check processes.

![Home - Dependency Check](https://github.com/LICE-dev/swane/assets/65612564/6951aeff-3692-49c8-9ba4-5347c5cc1527)

If a dependency is missing or obsolete, an error message and a link to the dependency installation guide are displayed.

![Home - Dependency Error](https://github.com/LICE-dev/swane/assets/65612564/fad06444-4b11-4477-8d05-048d7485c706)

If a license or an optional dependency is missing, a warning message and a link to the referred instructions are displayed.

![Home - Dependency Warning](https://github.com/LICE-dev/swane/assets/65612564/12f82f5b-b319-41b2-b88f-bf3761bcdb37)

For a complete installation guide, see the **[[Getting Started|03-Getting-Started]]** section of this wiki.

> [!NOTE]
When **SWANe** starts for the first time, the user needs to choose a main working directory to store the subject subfolders.<br>
The user can change the main working directory in the application preferences.

![Choose Subject Folder Message](https://github.com/LICE-dev/swane/assets/65612564/a27da47d-6eb6-435e-8033-3b03af33c914)<br />

> [!NOTE]
After the selection of the working directory, **SWANe** will start the **Configuration Wizard**, to guide the user choosing the initial configuration.<br>
The user can restar the **Configuration Wizard** anytime clicking on the option into the **Tools** menu.

***

# Subject Tab

The user can create or load a subject using the **File** option on the application menu bar.

> [!NOTE]
The **Create new subject** option will create a new subject subfolder inside the **SWANe** main working directory. This subfolder will contain all the results, logs and info related to this subject and the workflows launched on its series (see the [**Advanced Info**](https://github.com/LICE-dev/swane/wiki/06-Advanced-Info) section for further details).<br>
After the creation of a subject subfolder, the user can access and modify it using the **Load existing subject** option and selecting the desired subject subfolder from inside the **SWANe** main working directory.

A subject tab consists of three subtabs: **Data Load** , **Workflow Execution** , and **Result export**.

![Subject Tab](https://github.com/LICE-dev/swane/assets/65612564/6f67f6dc-67fb-4c3f-bc54-729743f6cabe)

***

# Data Load subtab

In the **Data Load** subtab, the user can select a local folder or an archive (hard-disk, CD, DVD, pen drive, etc.) to scan for looking for DICOM files.

![Data Load - Scanning DICOM folder](https://github.com/LICE-dev/swane/assets/65612564/5e2732ba-5b3f-45f3-a41d-7fbdf9bc8111)

The found series are listed in the right section of the subtab.

> [!IMPORTANT]
The DICOM files must have the same Subject ID, otherwise **SWANe** will return an error.<br>
The Subject ID check has been implemented to avoid the erroneous loading of DICOM files referred to different subjects in the same subject folder.<br>
If DICOM files with different Subject IDs refer to the same subject, the workflows can still be executed by placing the files in different folders based on their Subject IDs.

> [!TIP]
Some data slots have tooltips to help the User to correctly use them.<br>
Move your mouse cursor on <img src="https://github.com/LICE-dev/swane/assets/65612564/e9ec3e62-8fc2-4828-8120-55c25e9320dd" alt="drawing" width="15"/> symbol, if any, to show the tooltip.

![Data Load - Scan DICOM results](https://github.com/LICE-dev/swane/assets/65612564/e4b5c9d6-724f-4691-9dbe-b13ddc948e65)

The user can select and copy a series to the subject's chart using one of the **Import** buttons in the left section.

It is also possible to delete a series from the subject's chart using the **Clear** button.

> [!IMPORTANT]
The **3D T1w** series is mandatory for the start of the workflow.

> [!TIP]
Turning on the **Automatic series classification** option into the **Global Settings**, **SWANe** will try to automatically classify the series loaded by the User into the right series slots.

![Data Load - Series Import](https://github.com/LICE-dev/swane/assets/65612564/456dc1bc-09ed-4519-af08-cdd3b7fe4980)

***

# Workflow subtab

The **Workflow Execution** subtab will be accessible after the load of at least the 3D T1w Series in the **Data Load** subtab.

In the **Workflow execution** subtab, the user can manage the preferences and execution of workflow types.

It is possible to choose between two sets of preset analyses preferences, labelled as **structural** and **morpho-functional**.

> [!NOTE]
At its creation, a subject inherits its **Workflow Preferences** from the application **Default Workflow Preferences** the user can set up via the homonym option under the **Tools** option on the application menu bar.

The user can set up the subject-specific workflow preferences by clicking the **Workflow preferences** button.

> [!IMPORTANT]
The **Subject Workflow Preference Window** will show only the tabs relative to a loaded series.<br>
The tabs relative to missing series will be automatically hide.

![Workflow - Subject Workflow Preferences](https://github.com/LICE-dev/swane/assets/65612564/79efa228-56f5-4a7f-a154-479c3622d344)

> [!IMPORTANT]
If an external dependency (e.g.: FreeSurfer for recon-all) or series (e.g.: DTI for tractography) is missing, relative analysis preferences will be disabled.

After setting preferences and clicking the **Generate SWANe workflow** button, **SWANe** will show the list of the chosen analyses on the left section of the tab.

![Workflow - Generate Workflow](https://github.com/LICE-dev/swane/assets/65612564/484aacd2-5f2f-4c1b-95fc-9428db5621b2)

The user can select one of the analyses on the left section to expand it, show its step list and display the workflow chart in the right section of the tab.

![Workflow - Workflow Chart](https://github.com/LICE-dev/swane/assets/65612564/667ff5bd-9681-45cc-8be0-851cad96f88f)

The user can start the workflow by clicking on the **Execute SWANe Workflow** button.

**SWANe** will display a status icon next to the steps of each analysis.

> [!IMPORTANT]
In case of error during the execution of one of the scheduled steps, **SWANe** will continue with the other analyses, if possible.

![Workflow - Workflow Execution](https://github.com/LICE-dev/swane/assets/65612564/4ec825c1-83b2-4a5b-a731-a27757708f2b)

By selecting a single step of the workflow the User can visualize:
- the execution folder
- the executed command, if any
- the execution time
- the output file and/or statistics

![Workflow - Step Info](https://github.com/user-attachments/assets/5e7e73db-6e53-4730-8800-006229162eac)

***

# Results Export subtab

The **Results export** subtab will be accessible after the first successful workflow execution of the subject.

In the **Results export** subtab, the user can view the results of the tests performed on the subject during the current or previous sessions.

![Results - Results Subtab](https://github.com/LICE-dev/swane/assets/65612564/9f7ed70d-3001-49ca-a019-40155bbf18d7)

> [!WARNING]
If the **results** folder is missing inside the subject folder, this subtab will be disabled until a new workflow execution is completed successfully for the subject.

If the optional external dependency **3D Slicer** is installed in the system, the user can export the analyses results to a 3D Slicer scene using the **Export results into Slicer scene** button.

**SWANe** will generate a 3D model of the tractography results and display functional maps on cortical surfaces, if available.

![Results - 3D Slicer Export](https://github.com/LICE-dev/swane/assets/65612564/12d86cc9-867a-44d5-af1b-b0081cef6be2)

***

# Application Settings

The user can customize the application settings using the **Tools --> Application Settings** window on the application menu bar.

The application settings consist in three subsections:
### **Global settings**
The base settings of the application.

![Application Settings - Global settings](https://github.com/user-attachments/assets/0ae9b026-1493-476f-a1a7-c79e1c1f40af)

### Performance
The options that affect the performance of the analyses.
- **Subject tab limit** is the maximum number of subjects the user can open at the same time.
- **CPU core limit per subject** is the maximum analysis steps each subject workflow can execute at the same time.
- **CPU management for multicore steps** is the performance policy for the parallel capable tools (e.g.: FSL bedpostx).
- **Exclude FreeSurfer Synth tools** disable the execution of Synth tools, as they may crash on some systems.
- **Enable CUDA for GPUable commands** enables the use of the GPU computing if an NVIDIA GPU is available on the machine.
- **GPU process limit per subject** is the maximum analysis steps each subject workflow can execute at the same time using the GPU (it should not exceed the number of physical GPU on the machine).

![Application Settings - Performance settings](https://github.com/user-attachments/assets/cf5a354e-bf4b-450d-9aa2-9818ea88525b)

### Synth Tools
To manage the usage of FreeSurfer Synth Tools.
WARNING! High performance but high RAM usage. **SWANe** will automatically disable some options to match User PC resource limits.
- **Use SynthStrip for brain extraction** instead of BET.
- **Use SynthMorph registration** instead of FLIRT/FNIRT.
- **Use Synth tools during recon-all**.

![Application Settings - Synth Tools settings](https://github.com/user-attachments/assets/ebe74fd6-d15e-4aea-bb2d-0c816484f888)

### Optional series
Activates the workflow optional series for:
- Venous MRA-Phase Contrast
- Venous CT
- Stereo-EEG CT
- 2D Flair
- 2D T2 Coronal
- Task fMRI
- Resting State fMRI

![Application Settings - Optional series](https://github.com/user-attachments/assets/19642169-e15f-4522-8129-cba6159365e0)

### Mail settings
The mail manager configuration window. It can be configured like any other mail client.
- **Enabled** toggles on/off the mail report sending service. If enabled, a mail report will be sent to the chosen email at each workflow completion.
- **Address** is the POP3/IMAP address of the mail host.
- **Port** is the port indicated in the mail host documentation.
- **Username** is the username used to log into the email. Usually it's the email address (e.g.: yourname@yourdomain.ext).
- **Password** is password used to log into the email. SWANe will encrypt this data to protect it.
- **Use SSL** allows the activation of SSL security protocol, if required by the mail host.
- **Use TLS** allows the activation of TLS security protocol, if required by the mail host. Not used if Use SSL is active.

![Application Settings - Mail settings](https://github.com/user-attachments/assets/edb51dc7-5ec5-49dd-aef5-cd69ed61759b)

***

# Default Workflow Preferences

The user can customize the default workflow preferences using the **Tools --> Default Workflow Preferences** window on the application menu bar.

The default workflow preferences window contains a subsection for each of the analyses that can be managed with SWANe.

At the creation of a subject, the default workflow preferences will be inherited by the specific subject workflow preferences.<br />
The user can customize the subject workflow preferences as explained in the **[[Workflow subtab|01-The-User-Interface#workflow-subtab]]** section.

# Tool References

**Tool References** includes information about all the tools used by **SWANe**.
For each tool the following information are shown:
- the command/name of the tool.
- the official website.
- the list of scientific references.

To access the Tool References click on the option into the **Help** menu.
The Tool References is accessible also from the **Workflow Step** information.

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
- When possible, provides the user the source of the solution proposed, both on SWANe documentation or externa documentation.

You can access the GPTs using the link in the footer bar of SWANe Client, or following this [**link**](https://realpython.com/installing-python/#how-to-install-python-on-linux).