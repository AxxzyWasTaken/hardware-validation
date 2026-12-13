# J700 Vulkan checks after the Mesa 46 update

On 13 December 2026 the [saved kernel](20261213-edge-453da1d9-boot.md) 453da1d981f9 ran with the 27.2 stub and Aura Stage 2 dev-b8c198bdd3c1. Fedora 45 reported mesa-aurora-vulkan-drivers 26.3.0-46. Borealis reported [Mesa e186063e44](https://github.com/aurora-silicon/mesa/commit/e186063e44a8d8191fdb74af5631d13b198a65c2) and one integrated Apple A18 Pro (G17P B1) device.

| Vulkan CTS 1.4.7.1-2-g3fd4ea318fe2 suite or case | Passed | Failed | Unsupported | Warnings | Waived |
|---|---:|---:|---:|---:|---:|
| dEQP-VK.api.smoke.* | 8/8 | 0 | 0 | 0 | 0 |
| dEQP-VK.mesh_shader.ext.smoke.monolithic.mesh_shader_triangle | 1/1 | 0 | 0 | 0 | 0 |
| dEQP-VK.mesh_shader.ext.smoke.monolithic.mesh_task_shader_triangle | 1/1 | 0 | 0 | 0 | 0 |

The hardware driver reported both `meshShader` and `taskShader` true. The feature list omitted `rayQuery`. A second vulkaninfo invocation with the same driver counted 186 device extensions, including `VK_EXT_mesh_shader` revision 1. It listed none of `VK_KHR_ray_query`, `VK_KHR_acceleration_structure` or `VK_KHR_ray_tracing_pipeline`. The test stopped before the ray workload. [Ray query remains unresolved](https://github.com/aurora-silicon/linux/issues/5996).

The machine ran on AC. The kernel error count stayed at two. No new GPU fault appeared during the three suites. SELinux stayed enforcing, no units failed and the test removed its temporary cache. See also the [four-scene GL runs](20261213-edge-453da1d9-gl-packages.md).
