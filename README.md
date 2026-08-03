<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Admin Dashboard</title>
    <!-- Bootstrap CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.10.0/font/bootstrap-icons.css" rel="stylesheet">
    <style>
        .sidebar { min-height: 100vh; background-color: #212529; }
        .sidebar a { color: #adb5bd; text-decoration: none; padding: 10px 15px; display: block; }
        .sidebar a:hover, .sidebar a.active { color: #fff; background-color: #0d6efd; }
    </style>
</head>
<body>

<div class="container-fluid">
    <div class="row">
        <!-- Sidebar Navigation -->
        <nav class="col-md-3 col-lg-2 d-md-block sidebar collapse p-0">
            <div class="p-3 text-white fs-4 fw-bold border-bottom border-secondary">
                AdminPanel
            </div>
            <ul class="nav flex-column mt-3">
                <li class="nav-item"><a href="#" class="active"><i class="bi bi-speedometer2 me-2"></i> Dashboard</a></li>
                <li class="nav-item"><a href="#"><i class="bi bi-people me-2"></i> Benutzer</a></li>
                <li class="nav-item"><a href="#"><i class="bi bi-box-seam me-2"></i> Produkte</a></li>
                <li class="nav-item"><a href="#"><i class="bi bi-gear me-2"></i> Einstellungen</a></li>
            </ul>
        </nav>

        <!-- Main Content -->
        <main class="col-md-9 ms-sm-auto col-lg-10 px-md-4 py-4">
            <h2 class="mb-4">Übersicht</h2>
            
            <!-- Cards Section -->
            <div class="row g-3 mb-4">
                <div class="col-md-4">
                    <div class="card text-white bg-primary p-3">
                        <div class="card-body">
                            <h5 class="card-title">Benutzer</h5>
                            <p class="card-text fs-3">1,245</p>
                        </div>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="card text-white bg-success p-3">
                        <div class="card-body">
                            <h5 class="card-title">Umsatz</h5>
                            <p class="card-text fs-3">€12,450</p>
                        </div>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="card text-white bg-warning p-3">
                        <div class="card-body">
                            <h5 class="card-title">Offene Tickets</h5>
                            <p class="card-text fs-3">18</p>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Table Section -->
            <div class="card">
                <div class="card-header fw-bold">Neueste Registrierungen</div>
                <div class="card-body">
                    <table class="table table-hover">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Name</th>
                                <th>E-Mail</th>
                                <th>Status</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td>1</td>
                                <td>Max Mustermann</td>
                                <td>max@example.com</td>
                                <td><span class="badge bg-success">Aktiv</span></td>
                            </tr>
                            <tr>
                                <td>2</td>
                                <td>Erika Musterfrau</td>
                                <td>erika@example.com</td>
                                <td><span class="badge bg-warning">Ausstehend</span></td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </main>
    </div>
</div>

</body>
</html># z1-admin-dashboard
Z1 Dashboard
