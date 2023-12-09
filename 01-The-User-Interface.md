**SWANe** includes an easy-to-use interface for managing patient records, importing DICOM images, generating and executing workflow, and exporting results.

***

## Home

The **HOME** tab of **SWANe** user interface shows the results of dependency presence and version check processes.

![Home - Dependency Check](https://github.com/LICE-dev/swane/assets/65612564/6951aeff-3692-49c8-9ba4-5347c5cc1527)

If a dependency is missing or obsolete, an error message and a link to the dependency installation guide is displayed.

![Home - Dependency Error](https://github.com/LICE-dev/swane/assets/65612564/fad06444-4b11-4477-8d05-048d7485c706)

If a license or an optional dependency is missing, a warning message and a link to the referred instructions is displayed.

![Home - Dependency Warning](https://github.com/LICE-dev/swane/assets/65612564/12f82f5b-b319-41b2-b88f-bf3761bcdb37)

For a complete installation guide, see the [**Getting Started**](https://github.com/LICE-dev/swane/wiki/03-Getting-Started) section of this wiki.

> :information_source: **Info**<br>
When **SWANe** starts for the first time, the user needs to to choose a master working directory to store the patient subfolders.<br>
The user can change the master working directory in the application preferences.

![Choose Patient Folder Message](https://github.com/LICE-dev/swane/assets/65612564/a27da47d-6eb6-435e-8033-3b03af33c914)

![Choose Patient Folder](https://github.com/LICE-dev/swane/assets/65612564/a4986807-0514-4689-a859-16cbd7ea5603)

***

## Patient Tab

The user can create or load a patient using the **File** option on the application menù bar.

> :information_source: **Info**<br>
The **Create new patient** option will create a new patient subfolder inside the **SWANe** master working directory. This subfolder will contain all the results, logs and info related to this patient and the workflows launched on its series (see the [**Advanced Info**](https://github.com/LICE-dev/swane/wiki/06-Advanced-Info) section for further details).<br>
After the creation of a patient subfolder, the user can access and modify it using the **Load existing patient** option and selecting the desired patient subfolder from inside the **SWANe** master working directory.

![Create Patient](https://github.com/LICE-dev/swane/assets/65612564/f975db91-d241-4ad5-abae-c945bdb2a25b)

![Create Patient Confirmation](https://github.com/LICE-dev/swane/assets/65612564/64297864-2646-4363-a362-2a71675c45c0)

A patient tab consists in three subtabs: **Data Load** , **Workflow Execution** , and **Result export**.

![Patient Tab](https://github.com/LICE-dev/swane/assets/65612564/6f67f6dc-67fb-4c3f-bc54-729743f6cabe)

## Data Load subtab

In the **Data Load** subtab the user can select a local folder or an archive (hard-disk, CD, DVD, pen drive, etc.) to scan for looking for DICOM files.

![Data Load - Scanning DICOM folder](https://github.com/LICE-dev/swane/assets/65612564/5e2732ba-5b3f-45f3-a41d-7fbdf9bc8111)

The found series are listed in the right section of the subtab.

> :warning: **Warning**<br>
The DICOM files must have the same Patient ID, otherwise SWANe will return an error.<br>
The Patient ID check has been implemented to avoid the erroneous loading of DICOM files referred to different patients in the same patient folder.<br>
If DICOM files with different Patient IDs refer to the same patient, the workflows can still be executed by placing the files in different folders based on their Patient IDs.

> :information_source: **Info**<br>
Some data slots have tooltips to help the User to correctly use them.<br>
Move your mouse cursor on **ⓘ** symbol, if any, to show the tooltip.

![Data Load - Scan DICOM results](https://github.com/LICE-dev/swane/assets/65612564/e4b5c9d6-724f-4691-9dbe-b13ddc948e65)

The user can select and copy a series to the patient's chart using one of the **Import** buttons in the left section.

It is also possible to delete a series from the patient's chart using the **Clear** button.

> :warning: **Warning**<br>
The **3D T1w** series is mandatory for the start of the workflow.

![Data Load - Series Import](https://github.com/LICE-dev/swane/assets/65612564/456dc1bc-09ed-4519-af08-cdd3b7fe4980)


## Workflow subtab

In the **Workflow execution** subtab the user can manage the preferences and execution of workflow types.

It is possible to choose between two sets of preset analyses preferences, labelled as **structural** and **morpho-functional**.

The user can change the default preferences clicking the **Workflow preferences** button.

![](RackMultipart20231204-1-abwxnz_html_302ff3ed781c1dce.png)

**Fig. 6 - Workflow subtab - Workflow selection**

ⓘInfo

If an external dependency (e.g.: FreeSurfer for recon-all) or series (e.g.: DTI for tractography) is missing, the relative analysis preference will be disabled.

 ![Shape6](RackMultipart20231204-1-abwxnz_html_a312b5277a843b6b.gif)

![](RackMultipart20231204-1-abwxnz_html_22e098eae0e2192e.png)

**Fig. 7 - Workflow subtab - Workflow preferences**

After setting preferences and clicking the **Generate SWANe workflow** button, SWANe will show the list of chosen analyses on the left section.

The user can click on one of the analyses on the left section to preview it in the right section.

![](RackMultipart20231204-1-abwxnz_html_cd686a9cd0ace0db.png)

**Fig. 8 - Workflow subtab - Workflow execution**

The user can start the workflow with the **Execute SWANe Workflow** button.

SWANe will display a status icon next to the steps of each analysis. The user can expand the list of phases of an analysis by clicking on the arrow next to its name.

ⓘInfo

In case of error during the execution of one of the scheduled steps, SWANe will continue the other analyses, if possible.

 ![Shape7](RackMultipart20231204-1-abwxnz_html_a312b5277a843b6b.gif)

![](RackMultipart20231204-1-abwxnz_html_3ff883013a79df6d.png)

**Fig. 9 - Workflow subtab - Workflow processing**

## Results Export subtab

In the **Results export** subtab, the user can view the results of tests performed on the patient during the current or previous sessions.

⚠Warning

If there is a missing results folder in the patient's folder, this subtab will be disabled until the first workflow execution is finished.

 ![Shape8](RackMultipart20231204-1-abwxnz_html_601e26b3a76aaa0.gif)

ⓘInfo

If the optional external dependency 3D Slicer is installed in the system, the user can export the analysis results to a 3D Slicer scene using the **Export results into Slicer scene** button.

SWANe will generate a 3D model of the tractography results and display functional maps on cortical surfaces, if available.

 ![Shape9](RackMultipart20231204-1-abwxnz_html_f563f063fc5f5411.gif)

![](RackMultipart20231204-1-abwxnz_html_9fa3c54f7e4efa05.png)

**Fig. 10 - Result export subtab**
